import java.util.Arrays;
public class BankAccount {
    private int id;
    private long balance;
    private DataEntry[] history;
    private int historyCount =0;
    public BankAccount(){ 
        this.id=0;
        this.balance=0;
        this.history=new DataEntry[100];
    }
    public BankAccount(int id, long balance, DataEntry[] data){
        this.id=id;
        this.balance=balance;
        this.history=Arrays.copyOf(data, 100);
        for(DataEntry entry : data){
            if(entry != null && historyCount< history.length){
                historyCount++;
            }
        }
    }
    public long getBalance(){
        return this.balance;
    }
    public int getID(){
        return this.id;
    }
    public DataEntry[] getHistory(){
        return Arrays.copyOf(this.history, this.historyCount);
    }
    public void deposit(long amount){
        if (amount <= 0) {
            throw new IllegalArgumentException("Deposit must be positive");
        }
        if(historyCount >=history.length){
            throw new IllegalStateException("History is full");
        }
        this.balance+=amount;
        DataEntry data = new DataEntry(amount, "Deposit");
        history[historyCount] = data;
        historyCount++;
    }
    public void withdraw(long amount){
        if(amount <=0){
            throw new IllegalArgumentException("Withdraw must be positive");
        }
        if (amount > balance) {
            throw new IllegalStateException("Insufficient funds");
        }
        if(historyCount >=history.length){
            throw new IllegalStateException("History is full");
        }
        this.balance-=amount;
        DataEntry data = new DataEntry(amount, "Withdraw");
        history[historyCount] = data;
        historyCount++;
    }
}
