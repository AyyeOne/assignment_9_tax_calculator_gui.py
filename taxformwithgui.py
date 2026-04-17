from breezypythongui import EasyFrame

# Constants
TAX_RATE = 0.20
STANDARD_DEDUCTION = 10000.0
DEPENDENT_DEDUCTION = 3000.0


class TaxCalculator(EasyFrame):
    """Application window for the tax calculator."""

    def __init__(self):
        EasyFrame.__init__(self, title="Tax Calculator", width=300, height=200)

        # Labels and fields
        self.addLabel("Gross income", row=0, column=0)
        self.grossIncomeField = self.addFloatField(0.0, row=0, column=1)

        self.addLabel("Dependents", row=1, column=0)
        self.dependentsField = self.addIntegerField(0, row=1, column=1)

        self.computeButton = self.addButton("Compute", row=2, column=1,
                                            command=self.computeTax)

        self.addLabel("Total tax", row=3, column=0)
        self.taxField = self.addFloatField(0.0, row=3, column=1, precision=2)

    def computeTax(self):
        """Inputs the data and computes the tax."""
        grossIncome = self.grossIncomeField.getNumber()
        numDependents = self.dependentsField.getNumber()

        taxableIncome = grossIncome - STANDARD_DEDUCTION - \
                        DEPENDENT_DEDUCTION * numDependents
        incomeTax = taxableIncome * TAX_RATE

        self.taxField.setNumber(incomeTax)


def main():
    TaxCalculator().mainloop()


if __name__ == "__main__":
    main()