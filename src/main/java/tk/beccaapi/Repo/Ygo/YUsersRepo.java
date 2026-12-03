package tk.beccaapi.Repo.Ygo;

import org.springframework.data.mongodb.repository.MongoRepository;

import tk.beccaapi.Model.Ygo.YUsers;


public interface YUsersRepo extends MongoRepository<YUsers, String>{
    YUsers findByUserId(String userId);
}
