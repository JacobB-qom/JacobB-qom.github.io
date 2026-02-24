import java.io.*;
import java.net.*;
class TCPClient {
    public static void main(String argv[]) throws Exception{
        String sentence;
        String modifiedSentence;
        BufferedReader inFromUser = new BufferedReader(new InputStreamReader(System.in));
        Socket clientSocket = new Socket("localhost", 6789);
        DataOutputStream outToServer = new DataOutputStream(clientSocket.getOutputStream());
        BufferedReader inFromServer = new BufferedReader(new InputStreamReader(clientSocket.getInputStream()));
        System.out.println("Enter your name below.");
        sentence = inFromUser.readLine();
        System.out.println("Message sent to server.");
        outToServer.writeBytes(sentence + '\n');
        modifiedSentence = inFromServer.readLine();
        // receiving back the name entered, and the name of the server, checked
        System.out.println("FROM SERVER: YOUR NAME = " + modifiedSentence);
        modifiedSentence = inFromServer.readLine();
        System.out.println("FROM SERVER: SERVER NAME = " + modifiedSentence);
        System.out.println("Enter a number between 1 and 100 below to get a sum.");
        sentence = inFromUser.readLine();
        System.out.println("Message sent to server.");
        //Entering a number to the server, checked
        outToServer.writeBytes(sentence + '\n');
        modifiedSentence = inFromServer.readLine();
        // reading the result from the server, checked.
        System.out.println("FROM SERVER: SUM = " + modifiedSentence);
        // reading step 3 from the server, checked.
        modifiedSentence = inFromServer.readLine();
        System.out.println("Server will send its static data that it contains...");
        System.out.println("FROM SERVER: SERVER NAME AND NUMBER = " + modifiedSentence);
        clientSocket.close();
    }
}
