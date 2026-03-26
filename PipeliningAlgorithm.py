import CombinationalBlocks

def find_maximum_tpd(circuit_parent_nodes) : 
    """
    Given the parent nodes of our circuit, we can
    simply propagate through it and find the circuit with the 
    maximum propagational time delay
    """
    best_so_far = 0

    def recursive_helper(combinational_block) : 
        """
        go down the connections and find the maximum tpd of 
        the entire circuit 
        """
        if isinstance(combinational_block, CombinationalBlocks.VarSignal) : 
            return None
        
        #recursive case, go explore all outputs of the node
        nonlocal best_so_far
        best_so_far = max(best_so_far, combinational_block.tpd) 

        for other_block in combinational_block.outputs : 
            recursive_helper(other_block)
        
        return None

    for parent_block in circuit_parent_nodes : 
        #if our output is of type 
        recursive_helper(parent_block)
    
    return best_so_far

def assign_registers(Input_signals, circuit_parent_nodes) : 
    """
    Given the parent node of the circuits, we ought to assign registers
    in our sequential circuit such that the throughput is maximized

    """
    #first step, assign registers such that no components have larger tpd than 
    #maximum component tpd 
    max_tpd = find_maximum_tpd(circuit_parent_nodes) 

    def recursive_helper(node, tpd_so_far) : 

        if isinstance(node, CombinationalBlocks.VarSignal) : 

            if node.type == "input": 
                for next_connection in node.connections : 

                    #we don't have to place registers near input
                    max_registers = recursive_helper(next_connection, next_connection.tpd)
                    node.max_register = max(node.max_register, max_registers)

                    #it does not matter what this thing returns

                return node.max_register 
            
        #for combinational blocks, we have to check 
        for next_connection in node.outputs : 

            if isinstance(next_connection, CombinationalBlocks.VarSignal) : 
                #we have reached the end
                node.outputs[next_connection] = 1
                node.max_registers = 1 
        
                continue
            
            #check if there's already an existing register
            if node.outputs[next_connection] : 
                #simply ignore the logic cominig after this
                subsequent_registers = recursive_helper(next_connection, next_connection.tpd)

                node.max_registers = max(node.max_registers, subsequent_registers + 1)

                continue 

            add_register, next_tpd_so_far = 0, tpd_so_far + next_connection.tpd

            if next_tpd_so_far >  max_tpd : 
                # we have to put a register 
                add_register = add_register + 1
                next_tpd_so_far = next_connection.tpd
            
            subsequent_registers = recursive_helper(next_connection, next_tpd_so_far)

            node.max_registers = max(node.max_registers, add_register + subsequent_registers)

            #we need to increment the register edge 
            node.outputs[next_connection] = max(add_register, node.outputs[next_connection])
        
        return node.max_registers 
    
    #TODO : define another function that checks that the maximum registers for all node is valid
    def recursive_check(node) : 
        """
        make sure that in case of overlapping paths, the maximum value each register has
        is updated to the newest value
        """
        if isinstance(node, CombinationalBlocks.VarSignal) : 

            if node.type == "input" : 
                maximum_register = 0
                for next_connection in node.connections : 

                    maximum_register = max(maximum_register, recursive_check(next_connection) + node.connections[next_connection])
                
                node.max_register = maximum_register 

                return node.max_register 
        
        #for the case of combinational circuits, it's essentially the same idea 
        maximum_register = 0 
        for next_output in node.outputs : 

            if isinstance(next_output, CombinationalBlocks.VarSignal) : 
                maximum_register = max(maximum_register, node.outputs[next_output])
                continue
            
            #otherwise we have to check the value recursively
            maximum_register = max(maximum_register, recursive_check(next_output) + node.outputs[next_output])
        
        node.max_registers = maximum_register

        return maximum_register

    max_regs = 0
    for input_signal in Input_signals : 
        recursive_helper(input_signal, 0)
    
    for input_signal in Input_signals : 
        max_regs = max(max_regs, recursive_check(input_signal))

    return max_regs


def equalize_paths (input_signals) : 
    """
    Recall that a pipelined circuit must have equal register counts for each path. This function 
    will handle the addition of registers to certain edges such that all input output path passes
    through the same amount of registers. 
    """
    # base case is that if we have reached the block leading to the output signal

    def recursive_helper(node) : 
        """
        Modify the combinational block tree such that the register length constraint is satisfied.
        At every parent node, we check whether each connection has the same maximum register path 
        as others
        """
        if isinstance(node, CombinationalBlocks.VarSignal) : 

            #we will never reach a node with label output
            if node.type == "input" : 
                #loop through all the possible branches, use the maximum register
                #to check whether we need to add registers to the existing path, 
                #ensuring equal length throughout the nodes
                cur_max_register = node.max_register
                for connection in node.connections : 

                    #by convention signals will never be connected to another signal, 
                    #so we can assume that every single block therein is a combinational block
                    cur_reg_in_path = node.connections[connection]
                    max_subsequent_regs = connection.max_registers 

                    if cur_reg_in_path + max_subsequent_regs < cur_max_register : 
                        #reset the number of registers in the path such that path_regs + sub_regs = max
                        new_path_regs = cur_max_register - max_subsequent_regs
                        node.connections[connection] = new_path_regs
                    
                    #call the recursive function to check the blocks below it 
                    #TODO : add visited blocks set to avoid checking the same nodes twice. 
                    recursive_helper(connection)
        
        elif isinstance(node, CombinationalBlocks.SequentialBlock): 
            
            cur_max_register = node.max_registers 
            for output_connection in node.outputs : 

                cur_reg_in_path = node.outputs[output_connection]

                if isinstance(output_connection, CombinationalBlocks.VarSignal):
                    max_subsequent_regs = output_connection.max_register
                
                elif isinstance(output_connection, CombinationalBlocks.SequentialBlock) : 
                    max_subsequent_regs = output_connection.max_registers
                
                if cur_reg_in_path + max_subsequent_regs < cur_max_register : 
                    new_path_regs = cur_max_register - max_subsequent_regs

                    node.outputs[output_connection] = new_path_regs
                
                #call recursive_helper on the connection 
                #TODO : add visited blocks set to avoid checking the same nodes twice. 
                recursive_helper(output_connection)
    
    max_initial_regs = 0
    for input_signal in input_signals : 
        max_initial_regs = max(max_initial_regs, input_signal.max_register)

    for input_signal in input_signals :
        if input_signal.max_register < max_initial_regs : 
            #we need to update the maximum register in that path
            input_signal.max_register = max_initial_regs

        recursive_helper(input_signal)
    
    return 


def print_connections(input_signals) : 
    
    def print_recursive(node) : 
        """
        recursively goes down the combinational block to print all connections
        """
        if isinstance(node, CombinationalBlocks.VarSignal) : 
            print(f"Input Signal : {node.name}, Max_Registers : {node.max_register}")
            
            for connection in node.connections : 
                print(f"Input {node.name} is connected to block {connection.id} with {node.connections[connection]} register(s)")
                print('\n')
                print_recursive(connection)

        
        #we have a combinational block
        else : 
            print(f"Combinational Block : block {node.id}, Max_Registers : {node.max_registers}",'\n')

            for connection in node.outputs: 

                if isinstance(connection, CombinationalBlocks.VarSignal) : 
                    print(f"Block {node.id} ({node.tpd} t.u.) is connected to Output Signal {connection.name} with {node.outputs[connection]} register(s)")

                    continue 

                print(f"Block {node.id} ({node.tpd} t.u.) is connected to Block {connection.id} ({connection.tpd} t.u.) with {node.outputs[connection]} register(s)")
                print('\n')
                print_recursive(connection)

            return None

    for input_signal in input_signals : 
        print_recursive(input_signal)
        print('\n')

    return None 