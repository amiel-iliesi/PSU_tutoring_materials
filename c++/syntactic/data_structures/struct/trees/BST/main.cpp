#include "tree.h"

#include <print>

using namespace std;

int main()
{
	TreeNode* root = nullptr;

	insert(root, 5);
	insert(root, 2);
	insert(root, 8);
	insert(root, 7);
	insert(root, 10);
	insert(root, 6);
	insert(root, 9);

	// expecting: 2, 5, 6, 7, 8, 9, 1
	display(root);

	// expecting 5
	println("There are {} element(s) greater than the root.",
			greater_than_root(root));
	
	// expecting 3
	println("The tree has a height of {}.", height(root));
	
	// expecting 7
	println("Deallocated {} elements in the tree.", clear(root));

	return 0;
}
