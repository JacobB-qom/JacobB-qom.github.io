package chapter06;
public class Temperature {
	private double ftemp;
	public Temperature(double temp) {
		ftemp = temp;
	}
	public void setFahrenheit(double temp) {
		ftemp = temp;
	}
	public double getFahrenheit() {
			return ftemp;
	}
	// [FIXED by Claude] getCelsius() and getKelvin() originally modified `ftemp` directly:
	//   ftemp = (5.0/9.0) * (ftemp - 32.0);
	// This meant calling getCelsius() permanently changed the stored temperature,
	// so subsequent calls to getKelvin() or getCelsius() produced wrong results.
	// Fixed to use local variables so getters don't have side effects.
	public double getCelsius() {
		return (5.0/9.0) * (ftemp - 32.0);
	}
	public double getKelvin() {
		return ((5.0/9.0)*(ftemp-32.0)) + 273.0;
	}
}