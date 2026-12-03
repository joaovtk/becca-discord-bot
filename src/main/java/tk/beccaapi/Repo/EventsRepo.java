package tk.beccaapi.Repo;

import java.util.List;

import org.springframework.data.mongodb.repository.MongoRepository;

import tk.beccaapi.Model.Database.Events;



public interface  EventsRepo extends MongoRepository<Events, String>{
    Events findByEventName(String eventName);
    List<Events> findByCmd(String cmd);
}
