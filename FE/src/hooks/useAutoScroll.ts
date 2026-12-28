import { useRef, useEffect } from 'react';

export function useAutoScroll<T extends HTMLElement>(dependencies: unknown[]) {
  const elementRef = useRef<T>(null);

  useEffect(() => {
    if (elementRef.current) {
      elementRef.current.scrollTo({
        top: elementRef.current.scrollHeight,
        behavior: 'smooth',
      });
    }
  }, dependencies);

  return elementRef;
}
