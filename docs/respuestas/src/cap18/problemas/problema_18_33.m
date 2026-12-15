function problema_18_33()
  % Problema 18.33 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): inversa de un seno recortado y de un pulso.
  % a) 2 sen πω para |ω| < 1, cero fuera; b) (sen 2ω − sen ω)/ω + j(cos 2ω − cos ω)/ω.
  % Planteo: a) F es impar: f = (j/π) ∫ sen πω sen ωt dω entre −1 y 1, con producto a suma de cosenos; b) se agrupa
  % F = (j/ω)(e^(−j2ω) − e^(−jω)) = (e^(−jω) − e^(−j2ω))/jω, la de un pulso entre 1 y 2.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) f(t) = %s\n', '$\dfrac{2j\operatorname{sen} t}{\pi^{2} - t^{2}}$');
  printf('b) f(t) = %s\n', '$u(t - 1) - u(t - 2)$');
end
