import CombinationalBlocks
import PipeliningAlgorithm 

if __name__ == "__main__" : 
    
    #a more complicated circuit with more edges 

    # 2 Input Signals X and Y 
    InputX = CombinationalBlocks.VarSignal("X", "input")
    InputY = CombinationalBlocks.VarSignal("Y", "input")

    #10 combinational blocks 
    block0 = CombinationalBlocks.SequentialBlock(20, 1, 2) 
    block1 = CombinationalBlocks.SequentialBlock(20, 1, 2)
    block2 = CombinationalBlocks.SequentialBlock(30, 1, 2)
    block3 = CombinationalBlocks.SequentialBlock(20, 1, 2)
    block4 = CombinationalBlocks.SequentialBlock(20, 2, 2)
    block5 = CombinationalBlocks.SequentialBlock(30, 2, 2)
    block6 = CombinationalBlocks.SequentialBlock(60, 3, 1)
    block7 = CombinationalBlocks.SequentialBlock(30, 2, 1)
    block8 = CombinationalBlocks.SequentialBlock(30, 3, 1)

    #2 output Signals
    OutputZ = CombinationalBlocks.VarSignal("Z", "output")

    #connect combinational blocks 
    block0.connect(block1)
    block0.connect(block3)

    block1.connect(block2)
    block1.connect(block4)

    block2.connect(block5)
    block2.connect(block8)

    block3.connect(block4)
    block3.connect(block6)

    block4.connect(block5)
    block4.connect(block6)

    block5.connect(block7)
    block5.connect(block8)

    block6.connect(block7)

    block7.connect(block8)

    #Assign input signals 
    block0.assign_input(InputX)
    block6.assign_input(InputY)

    #Assign output Singals
    block8.assign_output(OutputZ)

    parent_blocks = CombinationalBlocks.SequentialBlock.ParentBlocks
    input_signals = CombinationalBlocks.VarSignal.InputSignals

    PipeliningAlgorithm.assign_registers(CombinationalBlocks.VarSignal.InputSignals, parent_blocks)
    PipeliningAlgorithm.print_connections(input_signals)
    
    #now we call the equalize paths
    PipeliningAlgorithm.equalize_paths(input_signals)
    print("============================ After calling the Equalizer Function ============================")
    PipeliningAlgorithm.print_connections(input_signals)


