class SequentialBlock : 

    """
    Represents the building block of each combinational circuit. 
    Each combinational block instance should have a connection; they will 
    have inputs and outputs to other combinational blocks or signals. 
    
    For pipelining, we are also interested in the number of pipelines down the 
    path of each combinational block. As a result, we will store that as well
    """
    def __name__(self) : 
        return f"block{self.id}"
    
    def id_generator () : 
        i = 0 

        while True : 
            yield i 
            i = i + 1

    class_gen = id_generator()

    #define a class parentblocks 
    ParentBlocks = []

    def __init__(self, tpd, input_count, output_count) : 
        """
        Initializes the combinational block tree
        """
        #define the block id for debugging
        self.id = next(SequentialBlock.class_gen)

        self.input_count = input_count
        self.output_count = output_count

        #Store the connections as a dictionary where each value represents the 
        #register count between blocks
        self.inputs = {}
        self.outputs = {}

        #take note of how many inputs are added
        self.input_connected, self.output_connected = 0, 0 

        self.parent_blocks = None
        self.tpd = tpd

        # # register count will be of interest
        # self.internal_reg = internal_reg
        self.max_registers = 0


    def connect(self, other_block) : 
        """
        connects two combinational blocks together. 
        """
        if self.output_connected == self.output_count : 
            AssertionError(f"No more output wires on {self.__name__}")

        elif other_block.input_connected == other_block.input_count : 
            AssertionError(f"No more input wires on {other_block.__name__}")

        self.outputs[other_block] = 0           #set default register connections to 0
        other_block.inputs[self] = 0            #set default register connections to 0

        #increment the assigned inputs and inputs
        self.output_connected += 1
        other_block.input_connected += 1

        other_block.parent_blocks = self.parent_blocks

        #When we connect two blocks together, we need to make sure
        #that register count stays the same across all paths from the 
        #parent block to the final output block

        #TODO: Define another function that will handle this 

        #This function will not know anything about the structure of our circuit
    
    def assign_input(self, signal) : 

        if self.input_connected == self.input_count : 
            AssertionError(f"Input terminals restricted to {self.input_count} pins")

        self.inputs[signal] = 0 
        signal.connections[self] = 0 

        if isinstance(signal, VarSignal) : 
            SequentialBlock.ParentBlocks.append(self)

    def assign_output(self, signal) : 
        
        if self.output_connected >= self.output_count : 
            AssertionError(f"Output terminals restricted to {self.output_count} pins")          

        self.outputs[signal] = 0
    
    @staticmethod
    def reset_class() : 
        SequentialBlock.ParentBlocks = []
        SequentialBlock.class_gen = SequentialBlock.id_generator() 


class ConstSignal : 
    """
    represents input / output voltages
    """
    def __init__ (self, value) : 
        self.value = value
        self.connections = {}
    

class VarSignal : 
    """
    represents input / output voltages
    """
    InputSignals = []

    def __init__ (self, name, type) : 

        #Add input signals to the input signals classes 

        self.name = name 
        self.type = type
        #we might need registers before the signal itself
        # self.registers = 0 
        self.max_register = 0 

        if type == "input" :
            self.connections = {}
            VarSignal.InputSignals.append(self)
        
        #TODO : add for output (if needed)
        if type == "output" : 
            self.max_register = 1



        
