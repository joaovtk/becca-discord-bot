package tk.beccaapi.Repo.Ygo;

import org.springframework.data.mongodb.repository.MongoRepository;

import tk.beccaapi.Model.Ygo.YCards;
import java.util.List;


public interface YCardsRepo extends MongoRepository<YCards, String> {
    YCards findByCardId(String cardId);
    List<YCards> findByUserId(String userId);
}
