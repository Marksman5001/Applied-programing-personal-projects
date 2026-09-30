import java.util.ArrayList;
import java.util.Scanner;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.io.IOException;
import java.util.List;
public class Practice {
    public static void main(String[] args) throws IOException{
        boolean running = true;
        ArrayList<BankAccount> accounts = new ArrayList<BankAccount>();
        
        List<String> lines = Files.readAllLines(Paths.get("Accounts.csv"));
        for(String line : lines){
            int historyCount=0;
            DataEntry[] historylist = new DataEntry[100];
            String[] values = line.split(",");
            int id=Integer.parseInt(values[0]);
            long balance = Long.parseLong(values[1]);
            String[] history = values[2].split("/");
            for(String entry : history){
                long value = Long.parseLong(entry.split("-")[0]);
                String transaction = entry.split("-")[1];
                DataEntry dataEntry = new DataEntry(value, transaction);
                historylist[historyCount]=dataEntry;
                historyCount++;
            }
            BankAccount account = new BankAccount(id, balance, historylist);
            accounts.add(account);
        }
        String choice;
        Scanner scanner = new Scanner(System.in);
        while(running){
            BankAccount choiceAccount = null;
            System.out.println("Welcome to Bank bank!\nPlease input bank id");
            choice=scanner.nextLine();
            for(BankAccount account : accounts){
                if(Integer.parseInt(choice)==account.getID()){
                    choiceAccount=account;
                    break;
                }
            }
            if(choiceAccount == null){
                System.out.println("Did not select an account, please try again.");
                continue;
            }
            else{
                System.out.println("Account selected!");
                while(true){
                    System.out.println("What would you like to do?\n1. See balance\n2. View history\n3. Deposit\n4. Withdraw\n0. Save and Quit");
                    choice=scanner.nextLine();
                    if(choice.equals("1")){
                        System.out.println("balance: " + choiceAccount.getBalance());
                        continue;
                    }
                    if(choice.equals("2")){
                        DataEntry[] gettingHistory = choiceAccount.getHistory();
                        for(DataEntry entry : gettingHistory){
                            System.out.println(entry.getTransaction()+": " + entry.getValue());
                        }
                        continue;
                    }
                    if(choice.equals("3")){
                        System.out.println("How much would you like to depost?");
                        long deposit =Long.parseLong(scanner.nextLine());
                        choiceAccount.deposit(deposit);
                        continue;
                    }
                    if(choice.equals("4")){
                        System.out.println("How much would you like to withdraw?");
                        long withdraw = Long.parseLong(scanner.nextLine());
                        choiceAccount.withdraw(withdraw);
                        continue;
                    }
                    if(choice.equals("0")){
                        running=false;
                        break;
                    }
                    
                }
            }

        }
        List<String> output = new ArrayList<>();
        for(BankAccount account : accounts){
            StringBuilder line =new StringBuilder();
            int id=account.getID();
            long balance = account.getBalance();
            DataEntry[] historylist = account.getHistory();
            line.append(id).append(",").append(balance).append(",");
             for (int i = 0; i < historylist.length; i++) {
                DataEntry entry = historylist[i];
                if (entry == null) {
                    continue;
                }
                if (i > 0) {
                    line.append("/");
                }
                line.append(entry.getValue())
                    .append("-")
                    .append(entry.getTransaction());
            }
            output.add(line.toString());
        }
        Files.write(Paths.get("Accounts.csv"), output);
        scanner.close();

    }
}
