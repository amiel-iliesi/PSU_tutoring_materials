struct TreeNode
{
	int data;
	TreeNode* left;
	TreeNode* right;

	TreeNode(int data,
			TreeNode* left=nullptr,
			TreeNode* right=nullptr);
};

// returns whether or not insert was successful. can fail if a duplicate exists 
// in the tree already
bool insert(TreeNode*& curr, int new_data);

void display(const TreeNode* root);
void display_helper(const TreeNode* curr, const TreeNode* last_node);

int greater_than_root(const TreeNode* root);
int size(const TreeNode* curr);

int height(const TreeNode* curr, int depth=0);

// return nodes cleared (AKA size of tree before deallocation)
int clear(TreeNode*& curr);
