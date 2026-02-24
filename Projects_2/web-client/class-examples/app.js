var weightTextField;
var heightTextField;
var calculateButton;
var bmiOutput;
function start(){
  console.log("start");

  weightTextField = document.getElementById("weight");
  heightTextField = document.getElementById("height");
  calculateButton = document.getElementById("button");
  bmiOutput = document.getElementById("result");

  calculateButton.addEventListener("click", calculate, false);
}
function calculate(){
  console.log("calculate()");

  var weight = parseFloat(weightTextField.value);
  var height = parseFloat(heightTextField.value);

  var bmi = weight / (height * height);

  bmiOutput.innerHTML = "BMI = " + bmi;
}
window.addEventListener("load", start, false);
