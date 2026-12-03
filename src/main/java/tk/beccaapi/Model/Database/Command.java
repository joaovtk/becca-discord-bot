package tk.beccaapi.Model.Database;

import lombok.Getter;
import lombok.Setter;

@Setter 
@Getter 
public class Command {
    private String cmdName;
    private String category;

    public Command(String cmdName, String category){
        this.cmdName = cmdName;
        this.category = category;
    }
}
