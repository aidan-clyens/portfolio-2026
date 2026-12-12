import { HttpClient } from "@angular/common/http";
import { inject, Injectable } from "@angular/core";
import { Project } from "../models/projects.data";

@Injectable({ providedIn: 'root'})
export class ApiService {
    
    private http = inject(HttpClient);

    public hello() {
        this.http.post('http://127.0.0.1:3000/hello', {});
    }

    public getProjects() {
        return this.http.get<Project[]>('/api/v1/projects');
    }
}
