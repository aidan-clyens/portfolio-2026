import { inject, Injectable, ResourceRef, Signal  } from '@angular/core';
import { HttpClient, httpResource, HttpResourceRef } from '@angular/common/http';
import { rxResource } from '@angular/core/rxjs-interop';
import { forkJoin, of, switchMap } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class FileService {

  readFile(path: Signal<string>): HttpResourceRef<string> {
    return httpResource.text(() => path(), { defaultValue: '' });
  }

  readMarkdownFile(path: Signal<string>): HttpResourceRef<string> {
    return httpResource.text(() => path(), { defaultValue: '' });
  }

  readJsonFiles<T>(dir: Signal<string>): ResourceRef<T[]> {
    const http = inject(HttpClient);
    return rxResource({
      params: () => dir(),
      stream: ({ params: base }) =>
        http.get<string[]>(`${base}/index.json`).pipe(
          switchMap(files =>
            files.length
              ? forkJoin(files.map(f => http.get<T>(`${base}/${f}`)))
              : of([] as T[])
          )
        ),
      defaultValue: [],
    });
  }
}
