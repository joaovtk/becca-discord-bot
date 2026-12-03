package tk.beccaapi.Model.Database;

import lombok.Getter;
import lombok.Setter;

@Setter 
@Getter
public class Achievements {
    private String achievementsName;
    private String eventsId;
    private String[] arrayValues;

    public Achievements(String achievementsName, String eventsId, String[] arrayValues){
        this.achievementsName = achievementsName;
        this.eventsId = eventsId;
        this.arrayValues = arrayValues;
    }
}
