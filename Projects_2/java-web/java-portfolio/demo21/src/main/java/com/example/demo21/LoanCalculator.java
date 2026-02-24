package com.example.demo21;
import java.io.*;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;
import jakarta.servlet.annotation.*;
@WebServlet(name = "Loan Calculator", value = "/loan-servlet")
public class LoanCalculator {
    private double annualInterestRate;
    private int numberOfYears;
    private double loanAmount;
    private java.util.Date loanDate;

    /** Construct a loan with interest rate 2.5, 1 year, and $1000 */
    public LoanCalculator() {
        this(2.5, 1, 1000);
    }

    /** Construct a loan with specified annual interest rate,
     number of years and loan amount
     */
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws IOException {
        response.setContentType("text/html");
        PrintWriter out = response.getWriter();
        double annualInterestRate = 2.5;
        int numberOfYears = 1;
        double loanAmount = 1000;
        LoanCalculator loanCalculator = new LoanCalculator(annualInterestRate, numberOfYears, loanAmount);
        double monthlyPayment = loanCalculator.monthlyPayment();
        double totalPayment = loanCalculator.totalPayment();
        out.println("<html><body>");
        out.println("<h2>Loan Calculation Results</h2>");
        out.println("<p>Monthly Payment: " + monthlyPayment + "</p>");
        out.println("<p>Total Payment: " + totalPayment + "</p>");
        out.println("</body></html>");
    }
    protected void doPost(HttpServletRequest servletRequest, HttpServletResponse servletResponse) throws IOException{
        servletResponse.setContentType("text/html");
        PrintWriter out = servletResponse.getWriter();
        out.println(getLoanAmount());
        out.println(getLoanDate());
        out.println(getAnnualInterestRate());
        out.println(monthlyPayment());
        out.println(getNumberOfYears());
        out.println(totalPayment());
        out.println(getLoanDate());
    }
    public LoanCalculator(double annualInterestRate, int numberOfYears,
                          double loanAmount) {
        this.annualInterestRate = annualInterestRate;
        this.numberOfYears = numberOfYears;
        this.loanAmount = loanAmount;
        loanDate = new java.util.Date();
    }

    /** Return annualInterestRate */
    public double getAnnualInterestRate() {
        return annualInterestRate;
    }

    /** Set a new annualInterestRate */
    public void setAnnualInterestRate(double annualInterestRate) {
        this.annualInterestRate = annualInterestRate;
    }

    /** Return numberOfYears */
    public int getNumberOfYears() {
        return numberOfYears;
    }

    /** Set a new numberOfYears */
    public void setNumberOfYears(int numberOfYears) {
        this.numberOfYears = numberOfYears;
    }

    /** Return loanAmount */
    public double getLoanAmount() {
        return loanAmount;
    }

    /** Set a newloanAmount */
    public void setLoanAmount(double loanAmount) {
        this.loanAmount = loanAmount;
    }

    /** Find monthly payment */
    public double monthlyPayment() {
        double monthlyInterestRate = annualInterestRate / 1200;
        return loanAmount * monthlyInterestRate / (1 -
                (Math.pow(1 / (1 + monthlyInterestRate), numberOfYears * 12)));
    }

    /** Find total payment */
    public double totalPayment() {
        return monthlyPayment() * numberOfYears * 12;
    }

    /** Return loan date */
    public java.util.Date getLoanDate() {
        return loanDate;
    }
}