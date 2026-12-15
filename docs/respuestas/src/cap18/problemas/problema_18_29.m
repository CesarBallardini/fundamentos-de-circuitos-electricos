function problema_18_29()
  % Problema 18.29 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): inversas de impulsos, rectángulo y coseno.
  % a) 4δ(ω + 3) + δ(ω) + 4δ(ω − 3); b) 4u(ω + 2) − 4u(ω − 2); c) 6 cos 2ω.
  % Planteo: a) δ(ω ∓ ω0) ⇔ e^(±jω0t)/2π; b) integral inversa entre −2 y 2; c) 6 cos 2ω = 3e^(j2ω) + 3e^(−j2ω) y
  % e^(−jωt0) ⇔ δ(t − t0).
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) f(t) = %s\n', '$\dfrac{1}{2\pi} + \dfrac{4}{\pi}\cos 3t$');
  printf('b) g(t) = %s\n', '$\dfrac{4\operatorname{sen} 2t}{\pi t}$');
  printf('c) h(t) = %s\n', '$3\delta(t + 2) + 3\delta(t - 2)$');
end
