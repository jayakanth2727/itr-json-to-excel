
def extract_data(all_data):
    data = all_data.get("json_data")

    itr = data["ITR"]["ITR1"]

    result_rows=[["(A)Taxable Income from Salary", "A", itr["ITR1_IncomeDeductions"]           ["IncomeFromSal"]],
            ["(B)Income from House Property", "B", itr["ITR1_IncomeDeductions"]["IncomeNotifiedOther89A"]],
            ["(C)Profits and Gains from Business and Profession","C",0],
            ["(D)Income from Short Term Capital Gains as per Applicable Rates", "D",0],
            ["(E)Income from Long Term Capital Gains as per Applicable Rates","E",0],
            ["(F)Income from Other Sources", "F", itr["ITR1_IncomeDeductions"]["IncomeOthSrc"]],
            ["(G)Total of Head-Wise Income", "G = A+B+C+D+E+F",0],
            ["(H)Total Losses of Current Year and Brought Forward Losses Set Off", "H","0"],
            ["(I)Gross Total Income","I = G-H", itr["ITR1_IncomeDeductions"]["GrossTotIncome"]],
            ["(J)Total Deductions under Chapter VI-A","J",itr["ITR1_IncomeDeductions"]["DeductUndChapVIA"]["TotalChapVIADeductions"]],
            ["(K)Deductions under Section 10AA","K",0],
            ["(L)Income not Forming Part of Total Income","L",0],
            ["(M)Total Taxable Income","M = I-J-K-L", itr["ITR1_IncomeDeductions"]["TotalIncome"]],
            ["(N)Income Chargeable to Tax at Special Rates","N",0],
            ["(O)Net Agricultural Income","O",0],
            ["(P)Aggregate Income", "P",0 ],
            ["(Q)Deemed Income under Section 115JC/115JB", "Q", 0],
            ["(R)Total Tax Payable on Deemed Total Income", "R", 0],
            ["(S)Tax Payable on Total Income", "S", itr["ITR1_TaxComputation"]["TotalTaxPayable"]],
            ["(T)Rebate under Section 87A", "T", itr["ITR1_TaxComputation"]["Rebate87A"]],
            ["(U)Tax Payable after Rebate","U = S-T", itr ["ITR1_TaxComputation"]["TaxPayableOnRebate"]],
            ["(V)Total Surcharge","V","0"],
            ["(W)Health and Education Cess @4%","W=0.04*(U+V)",0],
            ["(X)Gross Tax Liability","X = U+V+W", itr["ITR1_TaxComputation"]["GrossTaxLiability"]],
            ["(Y)Gross Tax Payable", "Y=max(R,X)",0]
          ]

    all_data["result_rows"] = result_rows
    all_data["status"] = "preprocess"
    return all_data