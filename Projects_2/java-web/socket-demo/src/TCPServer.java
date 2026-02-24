import java.io.*;
import java.net.*;
class TCPServer {
    public static void main(String argv[]) throws Exception {
        String clientSentence;
        String capitalizedSentence;
        String tag = "Server of Jacob Brenner, on localhost";
        int number = 5;
        int math;
        String error = "Input out of range. Terminating program.";
        ServerSocket welcomeSocket = new ServerSocket(6789);
        while (true) {
            Socket connectionSocket = welcomeSocket.accept();
            BufferedReader inFromClient = new BufferedReader(new InputStreamReader(connectionSocket.getInputStream()));
            DataOutputStream outToClient = new DataOutputStream(connectionSocket.getOutputStream());
            clientSentence = inFromClient.readLine();
            // display the clients name extracted from the input from the client, checked
            // and display server name
            capitalizedSentence = clientSentence.toUpperCase() + '\n';
            outToClient.writeBytes(capitalizedSentence);
            capitalizedSentence = tag + '\n';
            outToClient.writeBytes(capitalizedSentence);
            // reading in a number between 1 and 100, checked
            clientSentence = inFromClient.readLine();
            // step 4, checks range, if out of range, program terminates, otherwise, steps 2 and 3 work fine, checked.
            if (Integer.parseInt(clientSentence) < 1 || Integer.parseInt(clientSentence) > 100) {
                capitalizedSentence = error + '\n';
                outToClient.writeBytes(capitalizedSentence);
                welcomeSocket.close();
            } else {
                math = Integer.parseInt(clientSentence) + number;
                // does the math after parsing an int from the string, checked
                // math = Integer.parseInt(clientSentence) + number;
                // gives CS the value of math as a string
                capitalizedSentence = String.valueOf(math) + '\n';
                outToClient.writeBytes(capitalizedSentence);
                //step 3, returning the server name and number to the client, checked
                capitalizedSentence = "Server name value: " + tag + ", Server number value: " + number + '\n';
                outToClient.writeBytes(capitalizedSentence);
            }
        }
    }
}