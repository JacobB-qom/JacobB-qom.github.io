package roulette;
// pocket 0 is green
// pockets 1-10, odd=red, even = black
// pockets 11-18, odd=black, even=red
// pockets 19-28, odd=red, even=black
// pockets 29-36, odd=black, even=red
public class RoulettePocket {
	private int pocketNumber;
	private String pocketColor;
	public RoulettePocket(int pocketNum) {
		pocketNumber = pocketNum;
	}
	public String getPocketColor() {
		if (pocketNumber == 0) {
			pocketColor = "green";
		}
		if (pocketNumber >= 1 && pocketNumber <= 10) {
			if (pocketNumber % 2 == 0) {
				pocketColor = "black";
			} else  {
				pocketColor = "red";
			}
		}
		if (pocketNumber >= 11 && pocketNumber <= 18) {
			if (pocketNumber % 2 == 0) {
				pocketColor = "red";
			} else {
				pocketColor = "black";
			}
		}
		if (pocketNumber >= 19 && pocketNumber <= 28) {
			if (pocketNumber % 2 == 0) {
				pocketColor = "black";
			} else {
				pocketColor = "red";
			}		
		}
		if (pocketNumber >= 29 && pocketNumber <= 36) {
			if (pocketNumber % 2 == 0) {
				pocketColor = "red";
			} else {
				pocketColor = "black";
			}			
		}
		return pocketColor;
	}
	
}
