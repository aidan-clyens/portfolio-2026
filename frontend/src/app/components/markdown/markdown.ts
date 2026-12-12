import { Component } from '@angular/core';
import { MarkdownComponent } from 'ngx-markdown';

@Component({
  imports: [MarkdownComponent],
  selector: 'app-markdown',
  styleUrl: './markdown.css',
  templateUrl: './markdown.html',
})
export class Markdown {

  protected content = "### My Title\n*Hello* World!";
}
