public class DataEntry {
    long value;
    String transaction;
    public DataEntry(){
        this.value=0;
        this.transaction="";
    }
    public DataEntry(long value, String transaction){
        this.value=value;
        this.transaction=transaction;
    }
    public long getValue(){
        return this.value;
    }
    public void setValue(long value){
        this.value=value;
    }
    public String getTransaction(){
        return this.transaction;
    }
    public void setTransaction(String transaction){
        this.transaction = transaction;
    }
}
