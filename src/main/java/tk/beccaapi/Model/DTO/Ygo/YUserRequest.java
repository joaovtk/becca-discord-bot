package tk.beccaapi.Model.DTO.Ygo;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;

public record YUserRequest(
    @NotNull 
    @NotBlank 
    String userId, 
    double yen
){}