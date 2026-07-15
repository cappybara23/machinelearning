import numpy.linalg as la

def cost_of_items(quantity, total):
    items = la.pinv(quantity).dot(total)
    return items
def rank_of_matrices(quantity, total):
    rank_of_quantity = la.matrix_rank(quantity)
    rank_of_total = la.matrix_rank(total)
    return rank_of_quantity, rank_of_total

def customer_cat(total):
    ricpor = []
    for i in range(len(total)):
        if total[i][0] < 200:
            ricpor.append("poor")
        elif total[i][0] >= 200:
            ricpor.append("rich")
    return ricpor

quantity=[[20, 6, 2],
          [16, 3, 6],
          [27, 6, 2],
          [19, 1, 2],
          [24, 4, 2],
          [22, 1, 5],
          [15, 4, 2],
          [18, 4, 2],
          [21, 1, 4],
          [16, 2, 4]]

total=[[386],	
        [289],	
        [393],	
        [110],	
        [280],	
        [167],	
        [271],	
        [274],	
        [148],	
        [198]	
        ]

print("Cost of items: ", cost_of_items(quantity, total))
print("Rank of matrices: ", rank_of_matrices(quantity, total))
print("Customer category: ", customer_cat(total))