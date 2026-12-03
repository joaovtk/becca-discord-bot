package tk.beccaapi.Controller;

import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import tk.beccaapi.Model.DTO.Request.AddEvents;
import tk.beccaapi.Model.Database.BaseResponse;
import tk.beccaapi.Model.Database.Events;
import tk.beccaapi.Repo.EventsRepo;

@RestController 
@RequestMapping("/events")
public class rcEvents {
    public final EventsRepo eventsRepo;
    public rcEvents(EventsRepo eventsRepo){
        this.eventsRepo = eventsRepo;
    }

    @PostMapping("/add")
    public BaseResponse addEvents(@RequestBody AddEvents body){
        Events event = new Events(body.cmd(), body.eventName(), body.params());
        if(eventsRepo.findByEventName(body.eventName()) == null){
            eventsRepo.save(event);
            return new BaseResponse("Logic added to Events", HttpStatus.OK);    
        }else {
            return new BaseResponse("Logic already exists in Events", HttpStatus.FORBIDDEN);    
        }
    }
}
