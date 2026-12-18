function problema_18_18()
  % Problema 18.18 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): demostración de cuatro propiedades.
  % Demostraciones de cuatro propiedades con la integral de definición.
  % Planteo: Cambio de variable o derivación bajo el signo integral en F(ω) = ∫ f(t)e^(−jωt) dt.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) F[f(t − t0)] = %s\n', '$e^{-j\omega t_0}F(\omega)$, con el cambio $\tau = t - t_0$ en la integral');
  printf('b) F[df/dt] = %s\n', '$j\omega F(\omega)$, integrando por partes, con $f(\pm\infty) = 0$');
  printf('c) F[f(−t)] = %s\n', '$F(-\omega)$, con el cambio $\tau = -t$');
  printf('d) F[t f(t)] = %s\n', '$j\,dF/d\omega$, porque $dF/d\omega = \int(-jt)f(t)e^{-j\omega t}dt$');
end
