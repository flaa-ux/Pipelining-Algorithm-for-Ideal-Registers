import CombinationalBlocks
import PipeliningAlgorithm

if __name__ == "__main__" : 

    #simulate the creation of our circuit
    #
    block1 = CombinationalBlocks.SequentialBlock(4, 1, 2)
    block2 = CombinationalBlocks.SequentialBlock(5, 1, 1)
    block3 = CombinationalBlocks.SequentialBlock(3, 1, 1)
    block4 = CombinationalBlocks.SequentialBlock(4, 2, 1)
    block5 = CombinationalBlocks.SequentialBlock(3, 1, 1)
    block6 = CombinationalBlocks.SequentialBlock(7, 1, 1)
    
    #connect 4 to 5 and 3 
    block1.connect(block2)
    block1.connect(block5)

    block2.connect(block3)
    block3.connect(block4)

    block5.connect(block6)
    block6.connect(block4)

    #Input Signal
    InputA = CombinationalBlocks.VarSignal("A", "input")
    OutputA = CombinationalBlocks.VarSignal("f(A)", "output")
    #assign wires 
    block1.assign_input(InputA)
    block4.assign_output(OutputA)

    #parent nodes will be all blocks with input containing VarSignal. 

    parent_blocks = CombinationalBlocks.SequentialBlock.ParentBlocks
    input_signals = CombinationalBlocks.VarSignal.InputSignals

    # find_maximum_tpd(parent_blocks)
    # print(InputA.connections)

    PipeliningAlgorithm.assign_registers(CombinationalBlocks.VarSignal.InputSignals, parent_blocks)
    PipeliningAlgorithm.print_connections(input_signals)

    #now we call the equalize paths
    PipeliningAlgorithm.equalize_paths(input_signals)
    print("============================ After calling the Equalizer Function ============================")
    PipeliningAlgorithm.print_connections(input_signals)

    

    


    