package tk.beccaapi.Model.Ygo;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import lombok.Getter;
import lombok.Setter;

@Setter
@Getter 
public class YCards {
    @NotNull 
    @NotBlank
    private String userId;
    @NotNull 
    @NotBlank
    private String cardId;
    private String cardName;
    private String imageUrl;

    public YCards(String userId, String cardId, String cardName, String imageUrl){
        this.userId = userId;
        this.cardId = cardId;
        this.cardName = cardName;
        this.imageUrl = imageUrl;
    }
}
