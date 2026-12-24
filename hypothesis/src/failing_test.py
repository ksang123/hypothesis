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
# Line number: 64
def test_run_failing_test_test_is_bst_imperative():
	max_depth=6
	current_depth=0
	low=0
	high=100
	parent=None
    if current_depth >= max_depth or high - low <= 1 or draw(st.booleans()):

    value = draw(st.integers(min_value=low + 1, max_value=high - 1))

    left = draw(rb_imperative_tree(

        max_depth=max_depth,

        current_depth=current_depth + 1,

        low=low,

        high=value,

        parent=None

    left = draw(rb_imperative_tree(

    right = draw(rb_imperative_tree(

        max_depth=max_depth,

        current_depth=current_depth + 1,

        low=value,

        high=high,

        parent=None

    right = draw(rb_imperative_tree(

    node = RBTreeImperative(value, Color.BLACK, parent)

    node.left = left

    node.right = right

    if left:

    if right:

        right.parent = node

    if parent is None and current_depth == 0:

        tree = RBTree()

        tree.root = node

        return tree

	shit = 0
	test_is_bst_imperative.hypothesis.inner_test(
		tree=tree,
		shit=shit,
	)

# Failure occurred in: RBTreesTest.py
# Line number: 71
def test_run_failing_test_test_is_bst_functional():
	depth=0
	max_depth=6
    if depth >= max_depth or draw(st.booleans()):

    value = draw(st.integers(min_value=0, max_value=100))

    left = draw(rb_functional_tree(depth=depth + 1, max_depth=max_depth))

    right = draw(rb_functional_tree(depth=depth + 1, max_depth=max_depth))

    node = RBTreeFunctional(value, Color.BLACK, left, right)

    return node

	test_is_bst_functional.hypothesis.inner_test(
		tree=tree,
	)

# Failure occurred in: RBTreesTest.py
# Line number: 75
def test_run_failing_test_test_simple():
	shit = 0
	test_simple.hypothesis.inner_test(
		shit=shit,
	)

