package tk.beccaapi.Repo;

import org.springframework.data.mongodb.repository.MongoRepository;

import tk.beccaapi.Model.Database.Achievements;



public interface AchievementsRepo extends  MongoRepository<Achievements, String>{
    Achievements findByAchievementsName(String achievementsName);
    Achievements[] findAchievementsByEventsId(String eventName);

}
