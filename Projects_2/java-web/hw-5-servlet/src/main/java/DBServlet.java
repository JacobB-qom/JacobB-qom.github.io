import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.io.PrintWriter;
import java.sql.*;

@WebServlet(name = "DBServlet", value = "name-servlet")
public class DBServlet extends HttpServlet {
    private PreparedStatement pstmt;

    public void initializeDB() throws SQLException, ClassNotFoundException {
        Class.forName("com.mysql.cj.jdbc.Driver");
        System.out.println("Driver loaded");
        Connection connection = DriverManager.getConnection(
                "jdbc:mysql://localhostL3306/babynames", "root", "root");
    }
    public void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {

        
    }

}