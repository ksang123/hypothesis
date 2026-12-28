# Failing tests extracted from Hypothesis

from RBTreesTest import (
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
	max_depth=6
	current_depth=0
	low=0
	high=100
	parent=None
if current_depth >= max_depth or high - low <= 1 or draw(st.booleans()):
    return None
doNothing()
value = draw(st.integers(min_value=low + 1, max_value=high - 1))
left = draw(rb_imperative_tree(max_depth=max_depth, current_depth=current_depth + 1, low=low, high=value, parent=None))
right = draw(rb_imperative_tree(max_depth=max_depth, current_depth=current_depth + 1, low=value, high=high, parent=None))
node = RBTreeImperative(value, Color.BLACK, parent)
node.left = left
node.right = right
if left:
    left.parent = node
if right:
    right.parent = node
if parent is None and current_depth == 0:
    tree = RBTree()
    tree.root = node
    return tree
else:
    return node
if current_depth >= max_depth or high - low <= 1 or draw(st.booleans()):
    return None
doNothing()
value = draw(st.integers(min_value=low + 1, max_value=high - 1))
left = draw(rb_imperative_tree(max_depth=max_depth, current_depth=current_depth + 1, low=low, high=value, parent=None))
right = draw(rb_imperative_tree(max_depth=max_depth, current_depth=current_depth + 1, low=value, high=high, parent=None))
node = RBTreeImperative(value, Color.BLACK, parent)
node.left = left
node.right = right
if left:
    left.parent = node
if right:
    right.parent = node
if parent is None and current_depth == 0:
    tree = RBTree()
    tree.root = node
    return tree
else:
    return node
if current_depth >= max_depth or high - low <= 1 or draw(st.booleans()):
    return None
doNothing()
value = draw(st.integers(min_value=low + 1, max_value=high - 1))
left = draw(rb_imperative_tree(max_depth=max_depth, current_depth=current_depth + 1, low=low, high=value, parent=None))
right = draw(rb_imperative_tree(max_depth=max_depth, current_depth=current_depth + 1, low=value, high=high, parent=None))
node = RBTreeImperative(value, Color.BLACK, parent)
node.left = left
node.right = right
if left:
    left.parent = node
if right:
    right.parent = node
if parent is None and current_depth == 0:
    tree = RBTree()
    tree.root = node
    return tree
else:
    return node
if current_depth >= max_depth or high - low <= 1 or draw(st.booleans()):
    return None
doNothing()
value = draw(st.integers(min_value=low + 1, max_value=high - 1))
left = draw(rb_imperative_tree(max_depth=max_depth, current_depth=current_depth + 1, low=low, high=value, parent=None))
right = draw(rb_imperative_tree(max_depth=max_depth, current_depth=current_depth + 1, low=value, high=high, parent=None))
node = RBTreeImperative(value, Color.BLACK, parent)
node.left = left
node.right = right
if left:
    left.parent = node
if right:
    right.parent = node
if parent is None and current_depth == 0:
    tree = RBTree()
    tree.root = node
    return tree
else:
    return node
if current_depth >= max_depth or high - low <= 1 or draw(st.booleans()):
    return None
doNothing()
value = draw(st.integers(min_value=low + 1, max_value=high - 1))
left = draw(rb_imperative_tree(max_depth=max_depth, current_depth=current_depth + 1, low=low, high=value, parent=None))
right = draw(rb_imperative_tree(max_depth=max_depth, current_depth=current_depth + 1, low=value, high=high, parent=None))
node = RBTreeImperative(value, Color.BLACK, parent)
node.left = left
node.right = right
if left:
    left.parent = node
if right:
    right.parent = node
if parent is None and current_depth == 0:
    tree = RBTree()
    tree.root = node
    return tree
else:
    return node
if current_depth >= max_depth or high - low <= 1 or draw(st.booleans()):
    return None
doNothing()
value = draw(st.integers(min_value=low + 1, max_value=high - 1))
left = draw(rb_imperative_tree(max_depth=max_depth, current_depth=current_depth + 1, low=low, high=value, parent=None))
right = draw(rb_imperative_tree(max_depth=max_depth, current_depth=current_depth + 1, low=value, high=high, parent=None))
node = RBTreeImperative(value, Color.BLACK, parent)
node.left = left
node.right = right
if left:
    left.parent = node
if right:
    right.parent = node
if parent is None and current_depth == 0:
    tree = RBTree()
    tree.root = node
    return tree
else:
    return node
	if current_depth >= max_depth or high - low <= 1 or False:
		tree = None
	else:
		doNothing()
		tree_value = 1
		tree_left = None
	#++++++++++++++++++++++++++++++++++++++++++++++++++
		tree_composite_strat3_max_depth=max_depth
		tree_composite_strat3_current_depth=current_depth + 1
		tree_composite_strat3_low=tree_value
		tree_composite_strat3_high=high
		tree_composite_strat3_parent=None
		if tree_composite_strat3_current_depth >= tree_composite_strat3_max_depth or tree_composite_strat3_high - tree_composite_strat3_low <= 1 or False:
			tree_composite_strat3 = None
		else:
			doNothing()
			tree_composite_strat3_value = 2
			tree_composite_strat3_left = None
		#++++++++++++++++++++++++++++++++++++++++++++++++++
			tree_composite_strat3_composite_strat3_max_depth=tree_composite_strat3_max_depth
			tree_composite_strat3_composite_strat3_current_depth=tree_composite_strat3_current_depth + 1
			tree_composite_strat3_composite_strat3_low=tree_composite_strat3_value
			tree_composite_strat3_composite_strat3_high=tree_composite_strat3_high
			tree_composite_strat3_composite_strat3_parent=None
			if tree_composite_strat3_composite_strat3_current_depth >= tree_composite_strat3_composite_strat3_max_depth or tree_composite_strat3_composite_strat3_high - tree_composite_strat3_composite_strat3_low <= 1 or False:
				tree_composite_strat3_composite_strat3 = None
			else:
				doNothing()
				tree_composite_strat3_composite_strat3_value = 3
				tree_composite_strat3_composite_strat3_left = None
			#++++++++++++++++++++++++++++++++++++++++++++++++++
				tree_composite_strat3_composite_strat3_composite_strat3_max_depth=tree_composite_strat3_composite_strat3_max_depth
				tree_composite_strat3_composite_strat3_composite_strat3_current_depth=tree_composite_strat3_composite_strat3_current_depth + 1
				tree_composite_strat3_composite_strat3_composite_strat3_low=tree_composite_strat3_composite_strat3_value
				tree_composite_strat3_composite_strat3_composite_strat3_high=tree_composite_strat3_composite_strat3_high
				tree_composite_strat3_composite_strat3_composite_strat3_parent=None
				if tree_composite_strat3_composite_strat3_composite_strat3_current_depth >= tree_composite_strat3_composite_strat3_composite_strat3_max_depth or tree_composite_strat3_composite_strat3_composite_strat3_high - tree_composite_strat3_composite_strat3_composite_strat3_low <= 1 or False:
					tree_composite_strat3_composite_strat3_composite_strat3 = None
				else:
					doNothing()
					tree_composite_strat3_composite_strat3_composite_strat3_value = 4
					tree_composite_strat3_composite_strat3_composite_strat3_left = None
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_max_depth=tree_composite_strat3_composite_strat3_composite_strat3_max_depth
					tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_current_depth=tree_composite_strat3_composite_strat3_composite_strat3_current_depth + 1
					tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_low=tree_composite_strat3_composite_strat3_composite_strat3_value
					tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_high=tree_composite_strat3_composite_strat3_composite_strat3_high
					tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_parent=None
					if tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_current_depth >= tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_max_depth or tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_high - tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_low <= 1 or False:
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3 = None
					else:
						doNothing()
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_value = 5
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_left = None
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_max_depth=tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_max_depth
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_current_depth=tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_current_depth + 1
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_low=tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_value
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_high=tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_high
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_parent=None
						if tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_current_depth >= tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_max_depth or tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_high - tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_low <= 1 or False:
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3 = None
						else:
							doNothing()
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_value = 6
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_left = None
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_right = None
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node = RBTreeImperative(tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_parent)
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node.left = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_left
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node.right = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_right
							if tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_left:
								tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_left.parent = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node
							if tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_right:
								tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_right.parent = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node
							if tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_parent is None and tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_current_depth == 0:
								tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_tree = RBTree()
								tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_tree.root = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node
								tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_tree
							else:
								tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_right = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node = RBTreeImperative(tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_parent)
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node.left = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_left
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node.right = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_right
						if tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_left:
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_left.parent = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node
						if tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_right:
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_right.parent = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node
						if tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_parent is None and tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_current_depth == 0:
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_tree = RBTree()
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_tree.root = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_tree
						else:
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node
				#--------------------------------------------------
					tree_composite_strat3_composite_strat3_composite_strat3_right = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3
					tree_composite_strat3_composite_strat3_composite_strat3_node = RBTreeImperative(tree_composite_strat3_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat3_parent)
					tree_composite_strat3_composite_strat3_composite_strat3_node.left = tree_composite_strat3_composite_strat3_composite_strat3_left
					tree_composite_strat3_composite_strat3_composite_strat3_node.right = tree_composite_strat3_composite_strat3_composite_strat3_right
					if tree_composite_strat3_composite_strat3_composite_strat3_left:
						tree_composite_strat3_composite_strat3_composite_strat3_left.parent = tree_composite_strat3_composite_strat3_composite_strat3_node
					if tree_composite_strat3_composite_strat3_composite_strat3_right:
						tree_composite_strat3_composite_strat3_composite_strat3_right.parent = tree_composite_strat3_composite_strat3_composite_strat3_node
					if tree_composite_strat3_composite_strat3_composite_strat3_parent is None and tree_composite_strat3_composite_strat3_composite_strat3_current_depth == 0:
						tree_composite_strat3_composite_strat3_composite_strat3_tree = RBTree()
						tree_composite_strat3_composite_strat3_composite_strat3_tree.root = tree_composite_strat3_composite_strat3_composite_strat3_node
						tree_composite_strat3_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat3_composite_strat3_tree
					else:
						tree_composite_strat3_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat3_composite_strat3_node
			#--------------------------------------------------
				tree_composite_strat3_composite_strat3_right = tree_composite_strat3_composite_strat3_composite_strat3
				tree_composite_strat3_composite_strat3_node = RBTreeImperative(tree_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat3_parent)
				tree_composite_strat3_composite_strat3_node.left = tree_composite_strat3_composite_strat3_left
				tree_composite_strat3_composite_strat3_node.right = tree_composite_strat3_composite_strat3_right
				if tree_composite_strat3_composite_strat3_left:
					tree_composite_strat3_composite_strat3_left.parent = tree_composite_strat3_composite_strat3_node
				if tree_composite_strat3_composite_strat3_right:
					tree_composite_strat3_composite_strat3_right.parent = tree_composite_strat3_composite_strat3_node
				if tree_composite_strat3_composite_strat3_parent is None and tree_composite_strat3_composite_strat3_current_depth == 0:
					tree_composite_strat3_composite_strat3_tree = RBTree()
					tree_composite_strat3_composite_strat3_tree.root = tree_composite_strat3_composite_strat3_node
					tree_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat3_tree
				else:
					tree_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat3_node
		#--------------------------------------------------
			tree_composite_strat3_right = tree_composite_strat3_composite_strat3
			tree_composite_strat3_node = RBTreeImperative(tree_composite_strat3_value, Color.BLACK, tree_composite_strat3_parent)
			tree_composite_strat3_node.left = tree_composite_strat3_left
			tree_composite_strat3_node.right = tree_composite_strat3_right
			if tree_composite_strat3_left:
				tree_composite_strat3_left.parent = tree_composite_strat3_node
			if tree_composite_strat3_right:
				tree_composite_strat3_right.parent = tree_composite_strat3_node
			if tree_composite_strat3_parent is None and tree_composite_strat3_current_depth == 0:
				tree_composite_strat3_tree = RBTree()
				tree_composite_strat3_tree.root = tree_composite_strat3_node
				tree_composite_strat3 = tree_composite_strat3_tree
			else:
				tree_composite_strat3 = tree_composite_strat3_node
	#--------------------------------------------------
		tree_right = tree_composite_strat3
		tree_node = RBTreeImperative(tree_value, Color.BLACK, parent)
		tree_node.left = tree_left
		tree_node.right = tree_right
		if tree_left:
			tree_left.parent = tree_node
		if tree_right:
			tree_right.parent = tree_node
		if parent is None and current_depth == 0:
			tree_tree = RBTree()
			tree_tree.root = tree_node
			tree = tree_tree
		else:
			tree = tree_node
	shit = 0
	test_is_bst_imperative.hypothesis.inner_test(
		tree=tree,
		shit=shit,
	)

# Failure occurred in: RBTreesTest.py
# Line number: 79
def test_run_failing_test_test_is_bst_functional():
	depth=0
	max_depth=6
if depth >= max_depth or draw(st.booleans()):
    return None
value = draw(st.integers(min_value=0, max_value=100))
left = draw(rb_functional_tree(depth=depth + 1, max_depth=max_depth))
right = draw(rb_functional_tree(depth=depth + 1, max_depth=max_depth))
node = RBTreeFunctional(value, Color.BLACK, left, right)
return node
if depth >= max_depth or draw(st.booleans()):
    return None
value = draw(st.integers(min_value=0, max_value=100))
left = draw(rb_functional_tree(depth=depth + 1, max_depth=max_depth))
right = draw(rb_functional_tree(depth=depth + 1, max_depth=max_depth))
node = RBTreeFunctional(value, Color.BLACK, left, right)
return node
if depth >= max_depth or draw(st.booleans()):
    return None
value = draw(st.integers(min_value=0, max_value=100))
left = draw(rb_functional_tree(depth=depth + 1, max_depth=max_depth))
right = draw(rb_functional_tree(depth=depth + 1, max_depth=max_depth))
node = RBTreeFunctional(value, Color.BLACK, left, right)
return node
if depth >= max_depth or draw(st.booleans()):
    return None
value = draw(st.integers(min_value=0, max_value=100))
left = draw(rb_functional_tree(depth=depth + 1, max_depth=max_depth))
right = draw(rb_functional_tree(depth=depth + 1, max_depth=max_depth))
node = RBTreeFunctional(value, Color.BLACK, left, right)
return node
	if depth >= max_depth or False:
		tree = None
	else:
		tree_value = 0
	#++++++++++++++++++++++++++++++++++++++++++++++++++
		tree_composite_strat2_depth=depth + 1
		tree_composite_strat2_max_depth=max_depth
		if tree_composite_strat2_depth >= tree_composite_strat2_max_depth or False:
			tree_composite_strat2 = None
		else:
			tree_composite_strat2_value = 0
		#++++++++++++++++++++++++++++++++++++++++++++++++++
			tree_composite_strat2_composite_strat2_depth=tree_composite_strat2_depth + 1
			tree_composite_strat2_composite_strat2_max_depth=tree_composite_strat2_max_depth
			if tree_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat2_max_depth or False:
				tree_composite_strat2_composite_strat2 = None
			else:
				tree_composite_strat2_composite_strat2_value = 0
			#++++++++++++++++++++++++++++++++++++++++++++++++++
				tree_composite_strat2_composite_strat2_composite_strat2_depth=tree_composite_strat2_composite_strat2_depth + 1
				tree_composite_strat2_composite_strat2_composite_strat2_max_depth=tree_composite_strat2_composite_strat2_max_depth
				if tree_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat2_max_depth or False:
					tree_composite_strat2_composite_strat2_composite_strat2 = None
				else:
					tree_composite_strat2_composite_strat2_composite_strat2_value = 0
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth=tree_composite_strat2_composite_strat2_composite_strat2_depth + 1
					tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth=tree_composite_strat2_composite_strat2_composite_strat2_max_depth
					if tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth or False:
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = None
					else:
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth=tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth + 1
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth=tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth
						if tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth or False:
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = None
						else:
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value = 0
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left = None
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right = None
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right)
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3_depth=tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth + 1
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3_max_depth=tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth
						if tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3_max_depth or False:
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3 = None
						else:
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3_value = 0
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3_left = None
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3_right = None
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3_left, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3_right)
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3 = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_composite_strat3
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right)
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node
				#--------------------------------------------------
					tree_composite_strat2_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat2
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_depth=tree_composite_strat2_composite_strat2_composite_strat2_depth + 1
					tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_max_depth=tree_composite_strat2_composite_strat2_composite_strat2_max_depth
					if tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_max_depth or False:
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3 = None
					else:
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2_depth=tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_depth + 1
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2_max_depth=tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_max_depth
						if tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2_max_depth or False:
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2 = None
						else:
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2_value = 0
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2_left = None
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2_right = None
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2_left, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2_right)
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_left = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3_depth=tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_depth + 1
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3_max_depth=tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_max_depth
						if tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3_depth >= tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3_max_depth or False:
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3 = None
						else:
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3_value = 0
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3_left = None
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3_right = None
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3_left, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3_right)
							tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3 = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_composite_strat3
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_left, tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_right)
						tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3 = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3_node
				#--------------------------------------------------
					tree_composite_strat2_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat2_composite_strat3
					tree_composite_strat2_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat2_composite_strat2_right)
					tree_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat2_node
			#--------------------------------------------------
				tree_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat2
			#++++++++++++++++++++++++++++++++++++++++++++++++++
				tree_composite_strat2_composite_strat2_composite_strat3_depth=tree_composite_strat2_composite_strat2_depth + 1
				tree_composite_strat2_composite_strat2_composite_strat3_max_depth=tree_composite_strat2_composite_strat2_max_depth
				if tree_composite_strat2_composite_strat2_composite_strat3_depth >= tree_composite_strat2_composite_strat2_composite_strat3_max_depth or False:
					tree_composite_strat2_composite_strat2_composite_strat3 = None
				else:
					tree_composite_strat2_composite_strat2_composite_strat3_value = 0
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_depth=tree_composite_strat2_composite_strat2_composite_strat3_depth + 1
					tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_max_depth=tree_composite_strat2_composite_strat2_composite_strat3_max_depth
					if tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_max_depth or False:
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2 = None
					else:
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2_depth=tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_depth + 1
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2_max_depth=tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_max_depth
						if tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2_max_depth or False:
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2 = None
						else:
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2_value = 0
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2_left = None
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2_right = None
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2_right)
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_left = tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3_depth=tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_depth + 1
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3_max_depth=tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_max_depth
						if tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3_depth >= tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3_max_depth or False:
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3 = None
						else:
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3_value = 0
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3_left = None
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3_right = None
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3_left, tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3_right)
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3 = tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_composite_strat3
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_left, tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_right)
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2_node
				#--------------------------------------------------
					tree_composite_strat2_composite_strat2_composite_strat3_left = tree_composite_strat2_composite_strat2_composite_strat3_composite_strat2
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_depth=tree_composite_strat2_composite_strat2_composite_strat3_depth + 1
					tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_max_depth=tree_composite_strat2_composite_strat2_composite_strat3_max_depth
					if tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_depth >= tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_max_depth or False:
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3 = None
					else:
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2_depth=tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_depth + 1
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2_max_depth=tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_max_depth
						if tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2_depth >= tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2_max_depth or False:
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2 = None
						else:
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2_value = 0
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2_left = None
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2_right = None
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2_left, tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2_right)
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2 = tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_left = tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3_depth=tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_depth + 1
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3_max_depth=tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_max_depth
						if tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3_depth >= tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3_max_depth or False:
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3 = None
						else:
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3_value = 0
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3_left = None
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3_right = None
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3_left, tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3_right)
							tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3 = tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_right = tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_composite_strat3
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_left, tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_right)
						tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3 = tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3_node
				#--------------------------------------------------
					tree_composite_strat2_composite_strat2_composite_strat3_right = tree_composite_strat2_composite_strat2_composite_strat3_composite_strat3
					tree_composite_strat2_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat2_composite_strat3_left, tree_composite_strat2_composite_strat2_composite_strat3_right)
					tree_composite_strat2_composite_strat2_composite_strat3 = tree_composite_strat2_composite_strat2_composite_strat3_node
			#--------------------------------------------------
				tree_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat2_composite_strat3
				tree_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat2_right)
				tree_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat2_node
		#--------------------------------------------------
			tree_composite_strat2_left = tree_composite_strat2_composite_strat2
		#++++++++++++++++++++++++++++++++++++++++++++++++++
			tree_composite_strat2_composite_strat3_depth=tree_composite_strat2_depth + 1
			tree_composite_strat2_composite_strat3_max_depth=tree_composite_strat2_max_depth
			if tree_composite_strat2_composite_strat3_depth >= tree_composite_strat2_composite_strat3_max_depth or False:
				tree_composite_strat2_composite_strat3 = None
			else:
				tree_composite_strat2_composite_strat3_value = 0
			#++++++++++++++++++++++++++++++++++++++++++++++++++
				tree_composite_strat2_composite_strat3_composite_strat2_depth=tree_composite_strat2_composite_strat3_depth + 1
				tree_composite_strat2_composite_strat3_composite_strat2_max_depth=tree_composite_strat2_composite_strat3_max_depth
				if tree_composite_strat2_composite_strat3_composite_strat2_depth >= tree_composite_strat2_composite_strat3_composite_strat2_max_depth or False:
					tree_composite_strat2_composite_strat3_composite_strat2 = None
				else:
					tree_composite_strat2_composite_strat3_composite_strat2_value = 0
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_depth=tree_composite_strat2_composite_strat3_composite_strat2_depth + 1
					tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_max_depth=tree_composite_strat2_composite_strat3_composite_strat2_max_depth
					if tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_max_depth or False:
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2 = None
					else:
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2_depth=tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_depth + 1
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2_max_depth=tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_max_depth
						if tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2_max_depth or False:
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2 = None
						else:
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2_value = 0
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2_left = None
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2_right = None
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2_right)
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_left = tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3_depth=tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_depth + 1
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3_max_depth=tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_max_depth
						if tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3_depth >= tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3_max_depth or False:
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3 = None
						else:
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3_value = 0
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3_left = None
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3_right = None
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3_left, tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3_right)
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3 = tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_right = tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_composite_strat3
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_right)
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2_node
				#--------------------------------------------------
					tree_composite_strat2_composite_strat3_composite_strat2_left = tree_composite_strat2_composite_strat3_composite_strat2_composite_strat2
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_depth=tree_composite_strat2_composite_strat3_composite_strat2_depth + 1
					tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_max_depth=tree_composite_strat2_composite_strat3_composite_strat2_max_depth
					if tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_depth >= tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_max_depth or False:
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3 = None
					else:
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2_depth=tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_depth + 1
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2_max_depth=tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_max_depth
						if tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2_depth >= tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2_max_depth or False:
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2 = None
						else:
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2_value = 0
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2_left = None
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2_right = None
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2_left, tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2_right)
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2 = tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_left = tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3_depth=tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_depth + 1
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3_max_depth=tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_max_depth
						if tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3_depth >= tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3_max_depth or False:
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3 = None
						else:
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3_value = 0
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3_left = None
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3_right = None
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3_left, tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3_right)
							tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3 = tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_right = tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_composite_strat3
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_left, tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_right)
						tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3 = tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3_node
				#--------------------------------------------------
					tree_composite_strat2_composite_strat3_composite_strat2_right = tree_composite_strat2_composite_strat3_composite_strat2_composite_strat3
					tree_composite_strat2_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat3_composite_strat2_left, tree_composite_strat2_composite_strat3_composite_strat2_right)
					tree_composite_strat2_composite_strat3_composite_strat2 = tree_composite_strat2_composite_strat3_composite_strat2_node
			#--------------------------------------------------
				tree_composite_strat2_composite_strat3_left = tree_composite_strat2_composite_strat3_composite_strat2
			#++++++++++++++++++++++++++++++++++++++++++++++++++
				tree_composite_strat2_composite_strat3_composite_strat3_depth=tree_composite_strat2_composite_strat3_depth + 1
				tree_composite_strat2_composite_strat3_composite_strat3_max_depth=tree_composite_strat2_composite_strat3_max_depth
				if tree_composite_strat2_composite_strat3_composite_strat3_depth >= tree_composite_strat2_composite_strat3_composite_strat3_max_depth or False:
					tree_composite_strat2_composite_strat3_composite_strat3 = None
				else:
					tree_composite_strat2_composite_strat3_composite_strat3_value = 0
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_depth=tree_composite_strat2_composite_strat3_composite_strat3_depth + 1
					tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_max_depth=tree_composite_strat2_composite_strat3_composite_strat3_max_depth
					if tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_depth >= tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_max_depth or False:
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2 = None
					else:
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2_depth=tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_depth + 1
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2_max_depth=tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_max_depth
						if tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2_depth >= tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2_max_depth or False:
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2 = None
						else:
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2_value = 0
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2_left = None
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2_right = None
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2_left, tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2_right)
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2 = tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_left = tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3_depth=tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_depth + 1
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3_max_depth=tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_max_depth
						if tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3_depth >= tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3_max_depth or False:
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3 = None
						else:
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3_value = 0
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3_left = None
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3_right = None
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3_left, tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3_right)
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3 = tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_right = tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_composite_strat3
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_left, tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_right)
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2 = tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2_node
				#--------------------------------------------------
					tree_composite_strat2_composite_strat3_composite_strat3_left = tree_composite_strat2_composite_strat3_composite_strat3_composite_strat2
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_depth=tree_composite_strat2_composite_strat3_composite_strat3_depth + 1
					tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_max_depth=tree_composite_strat2_composite_strat3_composite_strat3_max_depth
					if tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_depth >= tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_max_depth or False:
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3 = None
					else:
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2_depth=tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_depth + 1
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2_max_depth=tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_max_depth
						if tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2_depth >= tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2_max_depth or False:
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2 = None
						else:
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2_value = 0
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2_left = None
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2_right = None
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2_left, tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2_right)
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2 = tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_left = tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3_depth=tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_depth + 1
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3_max_depth=tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_max_depth
						if tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3_depth >= tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3_max_depth or False:
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3 = None
						else:
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3_value = 0
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3_left = None
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3_right = None
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3_left, tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3_right)
							tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3 = tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_right = tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_composite_strat3
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_left, tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_right)
						tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3 = tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3_node
				#--------------------------------------------------
					tree_composite_strat2_composite_strat3_composite_strat3_right = tree_composite_strat2_composite_strat3_composite_strat3_composite_strat3
					tree_composite_strat2_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat3_composite_strat3_left, tree_composite_strat2_composite_strat3_composite_strat3_right)
					tree_composite_strat2_composite_strat3_composite_strat3 = tree_composite_strat2_composite_strat3_composite_strat3_node
			#--------------------------------------------------
				tree_composite_strat2_composite_strat3_right = tree_composite_strat2_composite_strat3_composite_strat3
				tree_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat2_composite_strat3_left, tree_composite_strat2_composite_strat3_right)
				tree_composite_strat2_composite_strat3 = tree_composite_strat2_composite_strat3_node
		#--------------------------------------------------
			tree_composite_strat2_right = tree_composite_strat2_composite_strat3
			tree_composite_strat2_node = RBTreeFunctional(tree_composite_strat2_value, Color.BLACK, tree_composite_strat2_left, tree_composite_strat2_right)
			tree_composite_strat2 = tree_composite_strat2_node
	#--------------------------------------------------
		tree_left = tree_composite_strat2
	#++++++++++++++++++++++++++++++++++++++++++++++++++
		tree_composite_strat3_depth=depth + 1
		tree_composite_strat3_max_depth=max_depth
		if tree_composite_strat3_depth >= tree_composite_strat3_max_depth or False:
			tree_composite_strat3 = None
		else:
			tree_composite_strat3_value = 0
		#++++++++++++++++++++++++++++++++++++++++++++++++++
			tree_composite_strat3_composite_strat2_depth=tree_composite_strat3_depth + 1
			tree_composite_strat3_composite_strat2_max_depth=tree_composite_strat3_max_depth
			if tree_composite_strat3_composite_strat2_depth >= tree_composite_strat3_composite_strat2_max_depth or False:
				tree_composite_strat3_composite_strat2 = None
			else:
				tree_composite_strat3_composite_strat2_value = 0
			#++++++++++++++++++++++++++++++++++++++++++++++++++
				tree_composite_strat3_composite_strat2_composite_strat2_depth=tree_composite_strat3_composite_strat2_depth + 1
				tree_composite_strat3_composite_strat2_composite_strat2_max_depth=tree_composite_strat3_composite_strat2_max_depth
				if tree_composite_strat3_composite_strat2_composite_strat2_depth >= tree_composite_strat3_composite_strat2_composite_strat2_max_depth or False:
					tree_composite_strat3_composite_strat2_composite_strat2 = None
				else:
					tree_composite_strat3_composite_strat2_composite_strat2_value = 0
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_depth=tree_composite_strat3_composite_strat2_composite_strat2_depth + 1
					tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_max_depth=tree_composite_strat3_composite_strat2_composite_strat2_max_depth
					if tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_max_depth or False:
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2 = None
					else:
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth=tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_depth + 1
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth=tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_max_depth
						if tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2_max_depth or False:
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = None
						else:
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value = 0
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left = None
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right = None
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2_left, tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2_right)
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_left = tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3_depth=tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_depth + 1
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3_max_depth=tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_max_depth
						if tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3_depth >= tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3_max_depth or False:
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3 = None
						else:
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3_value = 0
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3_left = None
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3_right = None
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3_left, tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3_right)
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3 = tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_right = tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_composite_strat3
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_left, tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_right)
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2_node
				#--------------------------------------------------
					tree_composite_strat3_composite_strat2_composite_strat2_left = tree_composite_strat3_composite_strat2_composite_strat2_composite_strat2
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_depth=tree_composite_strat3_composite_strat2_composite_strat2_depth + 1
					tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_max_depth=tree_composite_strat3_composite_strat2_composite_strat2_max_depth
					if tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_depth >= tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_max_depth or False:
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3 = None
					else:
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2_depth=tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_depth + 1
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2_max_depth=tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_max_depth
						if tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2_depth >= tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2_max_depth or False:
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2 = None
						else:
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2_value = 0
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2_left = None
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2_right = None
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2_left, tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2_right)
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2 = tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_left = tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3_depth=tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_depth + 1
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3_max_depth=tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_max_depth
						if tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3_depth >= tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3_max_depth or False:
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3 = None
						else:
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3_value = 0
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3_left = None
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3_right = None
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3_left, tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3_right)
							tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_right = tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_composite_strat3
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_left, tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_right)
						tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3 = tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3_node
				#--------------------------------------------------
					tree_composite_strat3_composite_strat2_composite_strat2_right = tree_composite_strat3_composite_strat2_composite_strat2_composite_strat3
					tree_composite_strat3_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat2_composite_strat2_left, tree_composite_strat3_composite_strat2_composite_strat2_right)
					tree_composite_strat3_composite_strat2_composite_strat2 = tree_composite_strat3_composite_strat2_composite_strat2_node
			#--------------------------------------------------
				tree_composite_strat3_composite_strat2_left = tree_composite_strat3_composite_strat2_composite_strat2
			#++++++++++++++++++++++++++++++++++++++++++++++++++
				tree_composite_strat3_composite_strat2_composite_strat3_depth=tree_composite_strat3_composite_strat2_depth + 1
				tree_composite_strat3_composite_strat2_composite_strat3_max_depth=tree_composite_strat3_composite_strat2_max_depth
				if tree_composite_strat3_composite_strat2_composite_strat3_depth >= tree_composite_strat3_composite_strat2_composite_strat3_max_depth or False:
					tree_composite_strat3_composite_strat2_composite_strat3 = None
				else:
					tree_composite_strat3_composite_strat2_composite_strat3_value = 0
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_depth=tree_composite_strat3_composite_strat2_composite_strat3_depth + 1
					tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_max_depth=tree_composite_strat3_composite_strat2_composite_strat3_max_depth
					if tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_depth >= tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_max_depth or False:
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2 = None
					else:
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2_depth=tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_depth + 1
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2_max_depth=tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_max_depth
						if tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2_depth >= tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2_max_depth or False:
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2 = None
						else:
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2_value = 0
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2_left = None
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2_right = None
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2_left, tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2_right)
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2 = tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_left = tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3_depth=tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_depth + 1
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3_max_depth=tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_max_depth
						if tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3_depth >= tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3_max_depth or False:
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3 = None
						else:
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3_value = 0
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3_left = None
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3_right = None
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3_left, tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3_right)
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3 = tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_right = tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_composite_strat3
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_left, tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_right)
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2 = tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2_node
				#--------------------------------------------------
					tree_composite_strat3_composite_strat2_composite_strat3_left = tree_composite_strat3_composite_strat2_composite_strat3_composite_strat2
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_depth=tree_composite_strat3_composite_strat2_composite_strat3_depth + 1
					tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_max_depth=tree_composite_strat3_composite_strat2_composite_strat3_max_depth
					if tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_depth >= tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_max_depth or False:
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3 = None
					else:
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2_depth=tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_depth + 1
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2_max_depth=tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_max_depth
						if tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2_depth >= tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2_max_depth or False:
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2 = None
						else:
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2_value = 0
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2_left = None
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2_right = None
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2_left, tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2_right)
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2 = tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_left = tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3_depth=tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_depth + 1
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3_max_depth=tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_max_depth
						if tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3_depth >= tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3_max_depth or False:
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3 = None
						else:
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3_value = 0
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3_left = None
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3_right = None
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3_left, tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3_right)
							tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_right = tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_composite_strat3
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_left, tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_right)
						tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3_node
				#--------------------------------------------------
					tree_composite_strat3_composite_strat2_composite_strat3_right = tree_composite_strat3_composite_strat2_composite_strat3_composite_strat3
					tree_composite_strat3_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat2_composite_strat3_left, tree_composite_strat3_composite_strat2_composite_strat3_right)
					tree_composite_strat3_composite_strat2_composite_strat3 = tree_composite_strat3_composite_strat2_composite_strat3_node
			#--------------------------------------------------
				tree_composite_strat3_composite_strat2_right = tree_composite_strat3_composite_strat2_composite_strat3
				tree_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat2_left, tree_composite_strat3_composite_strat2_right)
				tree_composite_strat3_composite_strat2 = tree_composite_strat3_composite_strat2_node
		#--------------------------------------------------
			tree_composite_strat3_left = tree_composite_strat3_composite_strat2
		#++++++++++++++++++++++++++++++++++++++++++++++++++
			tree_composite_strat3_composite_strat3_depth=tree_composite_strat3_depth + 1
			tree_composite_strat3_composite_strat3_max_depth=tree_composite_strat3_max_depth
			if tree_composite_strat3_composite_strat3_depth >= tree_composite_strat3_composite_strat3_max_depth or False:
				tree_composite_strat3_composite_strat3 = None
			else:
				tree_composite_strat3_composite_strat3_value = 0
			#++++++++++++++++++++++++++++++++++++++++++++++++++
				tree_composite_strat3_composite_strat3_composite_strat2_depth=tree_composite_strat3_composite_strat3_depth + 1
				tree_composite_strat3_composite_strat3_composite_strat2_max_depth=tree_composite_strat3_composite_strat3_max_depth
				if tree_composite_strat3_composite_strat3_composite_strat2_depth >= tree_composite_strat3_composite_strat3_composite_strat2_max_depth or False:
					tree_composite_strat3_composite_strat3_composite_strat2 = None
				else:
					tree_composite_strat3_composite_strat3_composite_strat2_value = 0
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_depth=tree_composite_strat3_composite_strat3_composite_strat2_depth + 1
					tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_max_depth=tree_composite_strat3_composite_strat3_composite_strat2_max_depth
					if tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_depth >= tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_max_depth or False:
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2 = None
					else:
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2_depth=tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_depth + 1
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2_max_depth=tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_max_depth
						if tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2_depth >= tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2_max_depth or False:
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2 = None
						else:
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2_value = 0
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2_left = None
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2_right = None
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2_left, tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2_right)
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2 = tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_left = tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3_depth=tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_depth + 1
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3_max_depth=tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_max_depth
						if tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3_depth >= tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3_max_depth or False:
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3 = None
						else:
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3_value = 0
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3_left = None
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3_right = None
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3_left, tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3_right)
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3 = tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_right = tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_composite_strat3
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_left, tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_right)
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2 = tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2_node
				#--------------------------------------------------
					tree_composite_strat3_composite_strat3_composite_strat2_left = tree_composite_strat3_composite_strat3_composite_strat2_composite_strat2
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_depth=tree_composite_strat3_composite_strat3_composite_strat2_depth + 1
					tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_max_depth=tree_composite_strat3_composite_strat3_composite_strat2_max_depth
					if tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_depth >= tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_max_depth or False:
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3 = None
					else:
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2_depth=tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_depth + 1
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2_max_depth=tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_max_depth
						if tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2_depth >= tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2_max_depth or False:
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2 = None
						else:
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2_value = 0
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2_left = None
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2_right = None
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2_left, tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2_right)
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2 = tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_left = tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3_depth=tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_depth + 1
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3_max_depth=tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_max_depth
						if tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3_depth >= tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3_max_depth or False:
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3 = None
						else:
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3_value = 0
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3_left = None
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3_right = None
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3_left, tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3_right)
							tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_right = tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_composite_strat3
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_left, tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_right)
						tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3 = tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3_node
				#--------------------------------------------------
					tree_composite_strat3_composite_strat3_composite_strat2_right = tree_composite_strat3_composite_strat3_composite_strat2_composite_strat3
					tree_composite_strat3_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat2_left, tree_composite_strat3_composite_strat3_composite_strat2_right)
					tree_composite_strat3_composite_strat3_composite_strat2 = tree_composite_strat3_composite_strat3_composite_strat2_node
			#--------------------------------------------------
				tree_composite_strat3_composite_strat3_left = tree_composite_strat3_composite_strat3_composite_strat2
			#++++++++++++++++++++++++++++++++++++++++++++++++++
				tree_composite_strat3_composite_strat3_composite_strat3_depth=tree_composite_strat3_composite_strat3_depth + 1
				tree_composite_strat3_composite_strat3_composite_strat3_max_depth=tree_composite_strat3_composite_strat3_max_depth
				if tree_composite_strat3_composite_strat3_composite_strat3_depth >= tree_composite_strat3_composite_strat3_composite_strat3_max_depth or False:
					tree_composite_strat3_composite_strat3_composite_strat3 = None
				else:
					tree_composite_strat3_composite_strat3_composite_strat3_value = 0
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_depth=tree_composite_strat3_composite_strat3_composite_strat3_depth + 1
					tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_max_depth=tree_composite_strat3_composite_strat3_composite_strat3_max_depth
					if tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_depth >= tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_max_depth or False:
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2 = None
					else:
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2_depth=tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_depth + 1
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2_max_depth=tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_max_depth
						if tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2_depth >= tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2_max_depth or False:
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2 = None
						else:
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2_value = 0
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2_left = None
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2_right = None
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2_left, tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2_right)
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2 = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_left = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3_depth=tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_depth + 1
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3_max_depth=tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_max_depth
						if tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3_depth >= tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3_max_depth or False:
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3 = None
						else:
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3_value = 0
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3_left = None
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3_right = None
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3_left, tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3_right)
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3 = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_right = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_composite_strat3
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_left, tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_right)
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2 = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2_node
				#--------------------------------------------------
					tree_composite_strat3_composite_strat3_composite_strat3_left = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat2
				#++++++++++++++++++++++++++++++++++++++++++++++++++
					tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_depth=tree_composite_strat3_composite_strat3_composite_strat3_depth + 1
					tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_max_depth=tree_composite_strat3_composite_strat3_composite_strat3_max_depth
					if tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_depth >= tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_max_depth or False:
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3 = None
					else:
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_value = 0
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2_depth=tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_depth + 1
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2_max_depth=tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_max_depth
						if tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2_depth >= tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2_max_depth or False:
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2 = None
						else:
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2_value = 0
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2_left = None
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2_right = None
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2_left, tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2_right)
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2 = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_left = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat2
					#++++++++++++++++++++++++++++++++++++++++++++++++++
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_depth=tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_depth + 1
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_max_depth=tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_max_depth
						if tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_depth >= tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_max_depth or False:
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3 = None
						else:
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_value = 0
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_left = None
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_right = None
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_left, tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_right)
							tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node
					#--------------------------------------------------
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_right = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_composite_strat3
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_left, tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_right)
						tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3_node
				#--------------------------------------------------
					tree_composite_strat3_composite_strat3_composite_strat3_right = tree_composite_strat3_composite_strat3_composite_strat3_composite_strat3
					tree_composite_strat3_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat3_composite_strat3_left, tree_composite_strat3_composite_strat3_composite_strat3_right)
					tree_composite_strat3_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat3_composite_strat3_node
			#--------------------------------------------------
				tree_composite_strat3_composite_strat3_right = tree_composite_strat3_composite_strat3_composite_strat3
				tree_composite_strat3_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_composite_strat3_value, Color.BLACK, tree_composite_strat3_composite_strat3_left, tree_composite_strat3_composite_strat3_right)
				tree_composite_strat3_composite_strat3 = tree_composite_strat3_composite_strat3_node
		#--------------------------------------------------
			tree_composite_strat3_right = tree_composite_strat3_composite_strat3
			tree_composite_strat3_node = RBTreeFunctional(tree_composite_strat3_value, Color.BLACK, tree_composite_strat3_left, tree_composite_strat3_right)
			tree_composite_strat3 = tree_composite_strat3_node
	#--------------------------------------------------
		tree_right = tree_composite_strat3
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

