import CombinationalBlocks
import PipeliningAlgorithm 

if __name__ == "__main__" : 
    
    #a more complicated circuit with more edges 

    # 2 Input Signals X and Y 
    InputX = CombinationalBlocks.VarSignal("X", "input")
    InputY = CombinationalBlocks.VarSignal("Y", "input")

    #10 combinational blocks 
    block0 = CombinationalBlocks.SequentialBlock(4, 1, 2) 
    block1 = CombinationalBlocks.SequentialBlock(5, 1, 1)
    block2 = CombinationalBlocks.SequentialBlock(3, 1, 1)
    block3 = CombinationalBlocks.SequentialBlock(4, 2, 1)
    block4 = CombinationalBlocks.SequentialBlock(3, 2, 1)
    block5 = CombinationalBlocks.SequentialBlock(7, 1, 2)
    block6 = CombinationalBlocks.SequentialBlock(3, 1, 2)
    block7 = CombinationalBlocks.SequentialBlock(5, 1, 1)
    block8 = CombinationalBlocks.SequentialBlock(4, 1, 1)
    block9 = CombinationalBlocks.SequentialBlock(3, 2, 1)

    #2 output Signals
    Output1 = CombinationalBlocks.VarSignal("out1", "output")
    Output2 = CombinationalBlocks.VarSignal("out2", "output")

    #connect combinational blocks 
    block0.connect(block1)
    block1.connect(block2)
    block2.connect(block3)

    block0.connect(block4)
    block4.connect(block5)
    block5.connect(block3)

    block6.connect(block4)
    block6.connect(block7)
    block7.connect(block8)
    block5.connect(block9)
    block8.connect(block9)

    #Assign input signals 
    block0.assign_input(InputX)
    block6.assign_input(InputY)

    #Assign output Singals
    block3.assign_output(Output1)
    block9.assign_output(Output2)

    parent_blocks = CombinationalBlocks.SequentialBlock.ParentBlocks
    input_signals = CombinationalBlocks.VarSignal.InputSignals

    PipeliningAlgorithm.assign_registers(CombinationalBlocks.VarSignal.InputSignals, parent_blocks)
    PipeliningAlgorithm.print_connections(input_signals)
    
    #now we call the equalize paths
    PipeliningAlgorithm.equalize_paths(input_signals)
    print("============================ After calling the Equalizer Function ============================")
    PipeliningAlgorithm.print_connections(input_signals)


