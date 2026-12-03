package tk.beccaapi.Model.Database;

import lombok.Getter;
import lombok.Setter;
import tk.beccaapi.Model.DTO.Enums.ParamsEvent;

@Setter 
@Getter 
public class Events {
    private String cmd;
    private String eventName;
    private ParamsEvent params;

    public Events(String cmd, String eventName, ParamsEvent params){
        this.cmd = cmd;
        this.eventName = eventName;
        this.params = params;
    }

}
