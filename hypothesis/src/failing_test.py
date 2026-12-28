# Failing tests extracted from Hypothesis

from RBTreesTest import (
    Color,
    RBTree,
    RBTreeFunctional,
    RBTreeImperative,
    doNothing,
    test_is_bst_functional,
    test_is_bst_imperative,
    test_simple,
)

from RBtrees import (
    RBTree,
    RBTreeFunctional,
)

# Failure occurred in: RBTreesTest.py
# Line number: 72
def test_run_failing_test_test_is_bst_imperative():
	max_depth = 6
	current_depth = 0
	low = 0
	high = 100
	parent = None
	current_depth >= max_depth or high - low <= 1 or False
	doNothing()
	tree_value = 1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_max_depth = max_depth
	tree_composite_strat1_current_depth = current_depth + 1
	tree_composite_strat1_low = low
	tree_composite_strat1_high = tree_value
	tree_composite_strat1_parent = None
	tree_composite_strat1_current_depth >= tree_composite_strat1_max_depth or tree_composite_strat1_high - tree_composite_strat1_low <= 1 or None
	tree_composite_strat1 = None
#--------------------------------------------------
	tree_left = tree_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_max_depth = max_depth
	tree_composite_strat2_current_depth = current_depth + 1
	tree_composite_strat2_low = tree_value
	tree_composite_strat2_high = high
	tree_composite_strat2_parent = None
	tree_composite_strat2_current_depth >= tree_composite_strat2_max_depth or tree_composite_strat2_high - tree_composite_strat2_low <= 1 or False
	doNothing()
	tree_composite_strat2_value = 2
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_current_depth = tree_composite_strat2_current_depth + 1
	tree_composite_strat2_composite_strat1_low = tree_composite_strat2_low
	tree_composite_strat2_composite_strat1_high = tree_composite_strat2_value
	tree_composite_strat2_composite_strat1_parent = None
	tree_composite_strat2_composite_strat1_current_depth >= tree_composite_strat2_composite_strat1_max_depth or tree_composite_strat2_composite_strat1_high - tree_composite_strat2_composite_strat1_low <= 1 or None
	tree_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_left = tree_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_current_depth = tree_composite_strat2_current_depth + 1
	tree_composite_strat2_composite_strat2_low = tree_composite_strat2_value
	tree_composite_strat2_composite_strat2_high = tree_composite_strat2_high
	tree_composite_strat2_composite_strat2_parent = None
	tree_composite_strat2_composite_strat2_current_depth >= tree_composite_strat2_composite_strat2_max_depth or tree_composite_strat2_composite_strat2_high - tree_composite_strat2_composite_strat2_low <= 1 or False
	doNothing()
	tree_composite_strat2_composite_strat2_value = 3
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_current_depth = tree_composite_strat2_composite_strat2_current_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_low = tree_composite_strat2_composite_strat2_low
	tree_composite_strat2_composite_strat2_composite_strat1_high = tree_composite_strat2_composite_strat2_value
	tree_composite_strat2_composite_strat2_composite_strat1_parent = None
	tree_composite_strat2_composite_strat2_composite_strat1_current_depth >= tree_composite_strat2_composite_strat2_composite_strat1_max_depth or tree_composite_strat2_composite_strat2_composite_strat1_high - tree_composite_strat2_composite_strat2_composite_strat1_low <= 1 or None
	tree_composite_strat2_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_current_depth = tree_composite_strat2_composite_strat2_current_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_low = tree_composite_strat2_composite_strat2_value
	tree_composite_strat2_composite_strat2_composite_strat2_high = tree_composite_strat2_composite_strat2_high
	tree_composite_strat2_composite_strat2_composite_strat2_parent = None
	tree_composite_strat2_composite_strat2_composite_strat2_current_depth >= tree_composite_strat2_composite_strat2_composite_strat2_max_depth or tree_composite_strat2_composite_strat2_composite_strat2_high - tree_composite_strat2_composite_strat2_composite_strat2_low <= 1 or False
	doNothing()
	tree_composite_strat2_composite_strat2_composite_strat2_value = 4
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_current_depth = tree_composite_strat2_composite_strat2_composite_strat2_current_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_low = tree_composite_strat2_composite_strat2_composite_strat2_low
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_high = tree_composite_strat2_composite_strat2_composite_strat2_value
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_parent = None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_current_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth or tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_high - tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_low <= 1 or None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_current_depth = tree_composite_strat2_composite_strat2_composite_strat2_current_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_low = tree_composite_strat2_composite_strat2_composite_strat2_value
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_high = tree_composite_strat2_composite_strat2_composite_strat2_high
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_parent = None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_current_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth or tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_high - tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_low <= 1 or False
	doNothing()
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value = 5
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_current_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_current_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_low = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_low
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_high = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_parent = None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_current_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth or tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_high - tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_low <= 1 or None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_current_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_current_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_low = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_high = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_high
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_parent = None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_current_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth or tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_high - tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_low <= 1 or False
	doNothing()
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value = 6
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_current_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_current_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_low = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_low
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_high = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_parent = None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_current_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth or tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_high - tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_low <= 1 or None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_current_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_current_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_low = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_high = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_high
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_parent = None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_current_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth or tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_high - tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_low <= 1 or None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node = RBTreeImperative(tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_parent)
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node.left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node.right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_parent is None and tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_current_depth == 0
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node = RBTreeImperative(tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_parent)
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node.left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node.right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right.parent = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_parent is None and tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_current_depth == 0
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat2_node = RBTreeImperative(tree_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_parent)
	tree_composite_strat2_composite_strat2_composite_strat2_node.left = tree_composite_strat2_composite_strat2_composite_strat2_left
	tree_composite_strat2_composite_strat2_composite_strat2_node.right = tree_composite_strat2_composite_strat2_composite_strat2_right
	tree_composite_strat2_composite_strat2_composite_strat2_left
	tree_composite_strat2_composite_strat2_composite_strat2_right
	tree_composite_strat2_composite_strat2_composite_strat2_right.parent = tree_composite_strat2_composite_strat2_composite_strat2_node
	tree_composite_strat2_composite_strat2_composite_strat2_parent is None and tree_composite_strat2_composite_strat2_composite_strat2_current_depth == 0
	tree_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat2_node = RBTreeImperative(tree_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_parent)
	tree_composite_strat2_composite_strat2_node.left = tree_composite_strat2_composite_strat2_left
	tree_composite_strat2_composite_strat2_node.right = tree_composite_strat2_composite_strat2_right
	tree_composite_strat2_composite_strat2_left
	tree_composite_strat2_composite_strat2_right
	tree_composite_strat2_composite_strat2_right.parent = tree_composite_strat2_composite_strat2_node
	tree_composite_strat2_composite_strat2_parent is None and tree_composite_strat2_composite_strat2_current_depth == 0
	tree_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_right = tree_composite_strat2_composite_strat2
	tree_composite_strat2_node = RBTreeImperative(tree_composite_strat2_value, Color.BLACK, tree_composite_strat2_parent)
	tree_composite_strat2_node.left = tree_composite_strat2_left
	tree_composite_strat2_node.right = tree_composite_strat2_right
	tree_composite_strat2_left
	tree_composite_strat2_right
	tree_composite_strat2_right.parent = tree_composite_strat2_node
	tree_composite_strat2_parent is None and tree_composite_strat2_current_depth == 0
	tree_composite_strat2 = tree_composite_strat2_node
#--------------------------------------------------
	tree_right = tree_composite_strat2
	tree_node = RBTreeImperative(tree_value, Color.BLACK, parent)
	tree_node.left = tree_left
	tree_node.right = tree_right
	tree_left
	tree_right
	tree_right.parent = tree_node
	parent is None and current_depth == 0
	tree_tree = RBTree()
	tree_tree.root = tree_node
	tree = tree_tree
	shit = 0
	test_is_bst_imperative.hypothesis.inner_test(
		tree=tree,
		shit=shit,
	)

# Failure occurred in: RBTreesTest.py
# Line number: 79
def test_run_failing_test_test_is_bst_functional():
	depth = 0
	max_depth = 6
	depth >= max_depth or False
	tree_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_depth = depth + 1
	tree_composite_strat1_max_depth = max_depth
	tree_composite_strat1_depth >= tree_composite_strat1_max_depth or False
	tree_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_depth = tree_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_left = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_right = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_left, tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_right)
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1 = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_left = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_left = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_right = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_left, tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_right)
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2 = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_right = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_left, tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_right)
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1 = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat1_left = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_left = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_right = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_left, tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_right)
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1 = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_left = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_left = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_right = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_left, tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_right)
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2 = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_right = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_left, tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_right)
	tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2 = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat1_right = tree_composite_strat1_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat1_composite_strat1_left, tree_composite_strat1_composite_strat1_composite_strat1_right)
	tree_composite_strat1_composite_strat1_composite_strat1 = tree_composite_strat1_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_left = tree_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_left = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_right = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_left, tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_right)
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1 = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_left = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_left = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_right = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_left, tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_right)
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2 = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_right = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_left, tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_right)
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1 = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat2_left = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_left = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_right = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_left, tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_right)
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1 = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_left = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_left = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_right = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_left, tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_right)
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_right = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_left, tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_right)
	tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2 = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_composite_strat2_right = tree_composite_strat1_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat1_composite_strat2_left, tree_composite_strat1_composite_strat1_composite_strat2_right)
	tree_composite_strat1_composite_strat1_composite_strat2 = tree_composite_strat1_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat1_right = tree_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat1_left, tree_composite_strat1_composite_strat1_right)
	tree_composite_strat1_composite_strat1 = tree_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_left = tree_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_depth = tree_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_left = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_right = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_left, tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_right)
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1 = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_left = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_left = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_right = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_left, tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_right)
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2 = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_right = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_left, tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_right)
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1 = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat1_left = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_left = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_right = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_left, tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_right)
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1 = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_left = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_left = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_right = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_left, tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_right)
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2 = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_right = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_left, tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_right)
	tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2 = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat1_right = tree_composite_strat1_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat2_composite_strat1_left, tree_composite_strat1_composite_strat2_composite_strat1_right)
	tree_composite_strat1_composite_strat2_composite_strat1 = tree_composite_strat1_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_left = tree_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_left = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_right = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_left, tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_right)
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1 = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_left = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_left = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_right = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_left, tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_right)
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2 = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_right = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_left, tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_right)
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1 = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat2_left = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_left = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_right = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_left, tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_right)
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1 = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_left = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left, tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right)
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_right = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_left, tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_right)
	tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_composite_strat2_right = tree_composite_strat1_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat2_composite_strat2_left, tree_composite_strat1_composite_strat2_composite_strat2_right)
	tree_composite_strat1_composite_strat2_composite_strat2 = tree_composite_strat1_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_composite_strat2_right = tree_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat1_composite_strat2_left, tree_composite_strat1_composite_strat2_right)
	tree_composite_strat1_composite_strat2 = tree_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat1_right = tree_composite_strat1_composite_strat2
	tree_composite_strat1_node = RBTreeFunctional(tree_composite_strat1_value, Color.BLACK, tree_composite_strat1_left, tree_composite_strat1_right)
	tree_composite_strat1 = tree_composite_strat1_node
#--------------------------------------------------
	tree_left = tree_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_depth = depth + 1
	tree_composite_strat2_max_depth = max_depth
	tree_composite_strat2_depth >= tree_composite_strat2_max_depth or False
	tree_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_depth = tree_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_left = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_right = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_left, tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_right)
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1 = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_left = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_left = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_right = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_left, tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_right)
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2 = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_right = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_left, tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_right)
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1 = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat1_left = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_left = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_right = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_left, tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_right)
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1 = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_left = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_right)
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_right = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_left, tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_right)
	tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2 = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat1_right = tree_composite_strat2_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat1_composite_strat1_left, tree_composite_strat2_composite_strat1_composite_strat1_right)
	tree_composite_strat2_composite_strat1_composite_strat1 = tree_composite_strat2_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_left = tree_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_left = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_right = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_left, tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_right)
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1 = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_left = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_left = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_right = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_left, tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_right)
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2 = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_right = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_left, tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_right)
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1 = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat2_left = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_left = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_right = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_left, tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_right)
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1 = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_right)
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_right)
	tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_composite_strat2_right = tree_composite_strat2_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat1_composite_strat2_left, tree_composite_strat2_composite_strat1_composite_strat2_right)
	tree_composite_strat2_composite_strat1_composite_strat2 = tree_composite_strat2_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat1_right = tree_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat1_left, tree_composite_strat2_composite_strat1_right)
	tree_composite_strat2_composite_strat1 = tree_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_left = tree_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_depth = tree_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_left = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_right = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_left, tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_right)
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1 = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_left = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_left, tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_right)
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_right = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_left, tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_right)
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1 = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat1_left = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_left = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_right = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_left, tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_right)
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1 = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_right)
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_left, tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_right)
	tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat1_right = tree_composite_strat2_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat1_left, tree_composite_strat2_composite_strat2_composite_strat1_right)
	tree_composite_strat2_composite_strat2_composite_strat1 = tree_composite_strat2_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_left, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_right)
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1 = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_left, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_right)
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_left, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_right)
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1 = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth or False
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_left, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_right)
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1 = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth or False
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value = 0
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat1
#++++++++++++++++++++++++++++++++++++++++++++++++++
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth + 1
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth or None
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = None
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right)
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right)
	tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat2_composite_strat2_right)
	tree_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat2
	tree_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat2_right)
	tree_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat2_node
#--------------------------------------------------
	tree_composite_strat2_right = tree_composite_strat2_composite_strat2
	tree_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_value, Color.BLACK, tree_composite_strat2_left, tree_composite_strat2_right)
	tree_composite_strat2 = tree_composite_strat2_node
#--------------------------------------------------
	tree_right = tree_composite_strat2
	tree_node = RBTreeFunctional(tree_value, Color.BLACK, tree_left, tree_right)
	tree = tree_node
	test_is_bst_functional.hypothesis.inner_test(
		tree=tree,
	)

# Failure occurred in: RBTreesTest.py
# Line number: 83
def test_run_failing_test_test_simple():
	shit = 0
	test_simple.hypothesis.inner_test(
		shit=shit,
	)

