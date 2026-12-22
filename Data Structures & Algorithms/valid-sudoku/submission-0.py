

'''

here is what i was thinking 

1. checking the sudoky whether it has the unique non-repeating numbers in the row, column and the 3x3 box as well


2. repetitive task: i am searching each number three times first for the box check another for the, row check and third for the column check.

3. so what if we create a map or key on the basis of which box are they part of it? or which row are they part of it or column so. we need such mechanism like this.


what would be that mechanism?  --- (been 10 minutes)

key, whch can click on same row, column or box


[row, col, box_no] --> hashset

so for a valid.


I wasted 20 minutes

now I have decided I will create three hashmaps for row, col and box mapping and each will be having hashset




'''


class Solution:


    # method for detcting which box it belongs

    def box_ind(self, row, col) -> int:
        virtual_row = row//3
        virtual_col = col//3
        return (virtual_row*3 + virtual_col)
        

        

    def isValidSudoku(self, board: List[List[str]]) -> bool:


        # mapping of box indexing
        box_mp = defaultdict(set)
        col_mp = defaultdict(set)
        row_mp = defaultdict(set)

        for row in range(len(board)):
            for col in range(len(board[0])):
                num = board[row][col]

                if num == '.':
                    continue
                
                virtual_box_ind = self.box_ind(row,col)

                # print(f"I am returning false{virtual_box_ind}")
                if (num in box_mp[virtual_box_ind]):
                    return False
                else:
                    box_mp[virtual_box_ind].add(num)
                
                if (num in row_mp[row]):
                    return False
                else:
                    row_mp[row].add(num)

                if (num in col_mp[col]):
                    return False
                else:
                    col_mp[col].add(num)
        
        return True

                
                
            









        