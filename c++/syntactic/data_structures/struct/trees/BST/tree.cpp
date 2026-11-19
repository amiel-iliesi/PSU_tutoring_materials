#include "tree.h"

#include <print> // print(), println()
#include <algorithm> // max()

using namespace std;

TreeNode::TreeNode(int _data, TreeNode* _left, TreeNode* _right):
	data(_data), left(_left), right(_right)
{}

bool insert(TreeNode*& curr, int new_data)
{
	// base case 1: found insert point
	if (not curr) {
		curr = new TreeNode(new_data);
		return true;
	}
	// base case 2: found duplicate; reject insertion
	else if (new_data == curr->data) {
		return false;
	}
	// recursive case 1: insert left
	else if (new_data < curr->data) {
		return insert(curr->left, new_data);
	}
	// recursive case 2: insert right
	else { // new_data > curr->data
		return insert(curr->right, new_data);
	}
}

void display(const TreeNode* root)
{
	if (not root) {
		println("tree is empty");
		return;
	}

	const TreeNode* last_node = root;
	while (last_node->right) {
		last_node = last_node->right;
	}

	display_helper(root, last_node);
}

void display_helper(const TreeNode* curr, const TreeNode* last_node)
{
	// base case
	if (not curr) {
		return;
	}

	display_helper(curr->left, last_node);

	if (curr != last_node) {
		print("{}, ", curr->data);
	}
	else {
		print("{}\n", curr->data);
	}

	display_helper(curr->right, last_node);
}

int greater_than_root(const TreeNode* root)
{
	if (not root) {
		return 0;
	}

	return size(root->right);
}

int size(const TreeNode* curr)
{
	// base case: hit null
	if (not curr) {
		return 0;
	}

	return size(curr->left) + size(curr->right) + 1;
}

int height(const TreeNode* curr, int depth) {
	if (not curr) {
		return depth-1; //-1 because curr does not exist
	}

	int left_height = height(curr->left, depth+1);
	int right_height = height(curr->right, depth+1);

	return max(left_height, right_height);
}

int clear(TreeNode*& curr)
{
	if (not curr) {
		return 0;
	}

	int removed = 0;

	// before we delete curr, use it's left and right members
	removed += clear(curr->left);
	removed += clear(curr->right);

	// now that we cleared it's sub-members, we can clear curr
	delete curr;
	curr = nullptr;
	++removed;

	return removed;
}
