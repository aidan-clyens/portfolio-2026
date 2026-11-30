import { Component, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { toSignal } from '@angular/core/rxjs-interop';
import { Projects } from '../projects/projects';

@Component({
  selector: 'app-home',
  imports: [Projects],
  templateUrl: './home.html',
  styleUrl: './home.css',
})
export class Home {

  private http = inject(HttpClient);
  about_me_contents = toSignal(
    this.http.get('data/aboutme.txt', { responseType: 'text'}),
    { initialValue: ''}
  );

}
