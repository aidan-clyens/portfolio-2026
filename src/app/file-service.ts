import { Injectable, Signal  } from '@angular/core';
import { httpResource, HttpResourceRef } from '@angular/common/http';

@Injectable({ providedIn: 'root' })
export class FileService {

  static readFile(path: Signal<string>): HttpResourceRef<string> {
    return httpResource.text(() => path(), { defaultValue: '' });
  }

  static readMarkdownFile(path: Signal<string>): HttpResourceRef<string> {
    return httpResource.text(() => path(), { defaultValue: '' });
  }
}
