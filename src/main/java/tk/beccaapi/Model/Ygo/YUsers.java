package tk.beccaapi.Model.Ygo;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import lombok.Getter;
import lombok.Setter;

@Setter 
@Getter 
public class YUsers {
    @NotNull 
    @NotBlank
    private String userId;
    private double yen;
    private String daily;
    public YUsers(String userId, double yen, String daily) {
        this.userId = userId;
        this.yen = yen;
        this.daily = daily;
    }
}
