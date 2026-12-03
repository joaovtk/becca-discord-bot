package tk.beccaapi.Model.DTO.Ygo;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;

public record YCardsRequest(
    @NotNull 
    @NotBlank 
    String userId, 
    @NotNull 
    @NotBlank 
    String cardId, 
    String cardName, String imageUrl) {
    
}
 