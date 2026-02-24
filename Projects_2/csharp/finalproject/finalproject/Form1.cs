using System;
using System.Diagnostics.Tracing;
using System.Linq;
using System.Runtime.InteropServices;

namespace finalproject
{
    public partial class Form1 : Form
    {
        class MoreThings
        {
            public int thingMethod1(int oneThing, int twoThing)
            {
                int sum = oneThing + twoThing;
                return sum;
            }
            public double thingMethod2(double firstThing, double secondThing)
            {
                double product = firstThing * secondThing;
                return product;
            }
        }
        class Things
        {
            public string Words { get; set; }
        }
        public Form1()
        {
            InitializeComponent();
        }

        private void Form1_Load(object sender, EventArgs e)
        {

        }

        private void button1_Click(object sender, EventArgs e)
        {
            int entry;
            if (int.TryParse(textBox1.Text, out entry))
            {
                double answer1 = entry + 2;
                MessageBox.Show($"{entry} + 2: " + answer1.ToString());
                double answer2 = Math.Sqrt(answer1);
                MessageBox.Show($"{answer1} square rooted: " + answer2.ToString());
                double answer3 = Math.Exp(answer2);
                MessageBox.Show($"e raised to the {answer2} power: " + answer3.ToString());
                double answer4 = Math.Pow(answer3, answer1);
                MessageBox.Show($"{answer3} raised to the power of {answer1}: " + answer4.ToString());
            }

        }

        private void button2_Click(object sender, EventArgs e)
        {
            thingBox1.Items.Add(textBox2.Text);

        }

        private void button3_Click(object sender, EventArgs e)
        {

        }

        private void button4_Click(object sender, EventArgs e)
        {

        }

        private void textBox1_TextChanged(object sender, EventArgs e)
        {

        }

        private void textBox2_TextChanged(object sender, EventArgs e)
        {

        }

        private void label3_Click(object sender, EventArgs e)
        {

        }

        private void button3_Click_1(object sender, EventArgs e)
        {
            int size = thingBox1.Items.Count;
            Things[] things = new Things[size];
            for (int i = 0; i < size; i++)
            {
                Things thing = new Things
                {
                    Words = thingBox1.Items[i].ToString()
                };
                things[i] = thing;
            }
            MessageBox.Show("the things will be displayed in ascending order.");
            var sorted1 = from value in things orderby value.Words descending select value;
            foreach (var item in sorted1)
            {
                MessageBox.Show(item.Words);
            }
        }
        private void button4_Click_1(object sender, EventArgs e)
        {
            int size = thingBox1.Items.Count;
            Things[] things = new Things[size];
            for (int u = 0; u < size; u++)
            {
                Things thing = new Things
                {
                    Words = thingBox1.Items[u].ToString()
                };
                things[u] = thing;
            }
            var sorted2 = from value in things orderby value.Words ascending select value;
            MessageBox.Show("the things will be displayed in descending order");
            foreach (var item in sorted2)
            {
                MessageBox.Show(item.Words);

            }
        }

        private void button5_Click(object sender, EventArgs e)
        {
            Random rand = new Random();
            int num1 = rand.Next(0, 10);
            int num2 = rand.Next(0, 10);
            MoreThings more = new MoreThings();
            int sum = more.thingMethod1(num1, num2);
            MessageBox.Show($"Random number 1 is: {num1}");
            MessageBox.Show($"random number 2 is: {num2}");
            MessageBox.Show(sum.ToString());
            double rand3 = rand.NextDouble();
            double rand4 = rand.NextDouble();
            MessageBox.Show($"Random number 1 is: {rand3}");
            MessageBox.Show($"Random number 2 is: {rand4}");
            double product = more.thingMethod2(rand3, rand4);
            MessageBox.Show(product.ToString());
        }

        private void button6_Click(object sender, EventArgs e)
        {
            int entry;
            if (int.TryParse(textBox3.Text, out entry))
            {
                if (entry == 1)
                {
                    int count = 0;
                    MessageBox.Show("I TOLD YOU NOT TO ENTER 1");
                    MessageBox.Show("FOR THAT, JUSTICE DEMANDS PENANCE");
                    MessageBox.Show("40 PENANCES COMMENCING");
                    while (count < 40)
                    {
                        MessageBox.Show("PENANCE " + (count + 1));
                        count++;
                    }
                    MessageBox.Show("Penance concluded");
                    MessageBox.Show("Next time, follow the instructions");
                }
                else if (entry != 1 && entry != 5)
                {
                    MessageBox.Show("Good job, you can read instructions!");
                    MessageBox.Show("For that, you get a prize.");
                    for (int i = 0; i < 10; i++)
                    {
                        MessageBox.Show("Congratulations!");
                    }
                }
                else if (entry == 5)
                {
                    int count = 0;
                    MessageBox.Show("YOU FOUND THE SECRET VALUE");
                    MessageBox.Show("FOR THAT, JUSTICE DEMANDS COMPENSATION");
                    MessageBox.Show("40 COMPENSATIONS COMMENCING");
                    while (count < 40)
                    {
                        MessageBox.Show("COMPENSATION " + (count + 1));
                        count++;
                    }
                    MessageBox.Show("Compensation concluded");
                    MessageBox.Show("I am now in severe debt");
                }
            }
        }
    }
}