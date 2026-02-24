using System;
using System.Windows.Forms;
using System.Drawing;

namespace CH14
{
    public partial class Form1 : Form
    {
        private int randint;
        private bool guessed = false;
        public Form1()
        {
            InitializeComponent();
            Random random = new Random();
            randint = random.Next(1, 1001);
        }
        private void button1_Click(object sender, EventArgs e)
        {
            int choice;
            if (int.TryParse(textBox1.Text, out choice))
            {
                label3.Visible = false;
                label4.Visible = false;
                label5.Visible = false;
                int difference = Math.Abs(randint - choice);
                MessageBox.Show("guess submitted");
                if (choice > randint)
                {
                    if (difference <= 50)
                    {
                        label3.Visible = true;
                        BackColor = Color.Red;
                    }
                    if (difference > 50)
                    {
                        label3.Visible = true;
                        BackColor = Color.Blue;
                    }
                }
                else if (choice < randint)
                {
                    if (difference <= 50)
                    {
                        label4.Visible = true;
                        BackColor = Color.Red;
                    }
                    if (difference > 50)
                    {
                        label4.Visible = true;
                        BackColor = Color.Blue;
                    }
                }
                else
                {
                    label5.Visible = true;
                    BackColor = Color.LawnGreen;
                    textBox1.Enabled = false;
                }
                if (choice > 1000 || choice < 1)
                {
                    MessageBox.Show("Enter a number between 1 and 1000");
                }
                guessed = true;
            }
        }
        private void Form1_Load(object sender, EventArgs e)
        {
        }
        private void button2_Click(object sender, EventArgs e)
        {
            textBox1.Enabled = true;
            textBox1.Text = string.Empty;
            BackColor = DefaultBackColor;
            Random random = new Random();
            randint = random.Next(1, 1001);
            label5.Visible = false;
            guessed = false;
        }
    }
}