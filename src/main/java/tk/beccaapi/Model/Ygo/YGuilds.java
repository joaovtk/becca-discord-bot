package tk.beccaapi.Model.Ygo;

import org.springframework.data.annotation.Id;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import lombok.Getter;
import lombok.Setter;

@Setter 
@Getter 
public class YGuilds {
    @NotNull 
    @NotBlank
    private String guildId;
    private int msgCount;
    private int multiplierCards;
    private Boolean dropEvent;

    public YGuilds(String guildId, int msgCount, int multiplierCards, Boolean dropEvent){
        this.guildId = guildId;
        this.msgCount = msgCount;
        this.multiplierCards = multiplierCards;
        this.dropEvent = dropEvent;
    }
}
