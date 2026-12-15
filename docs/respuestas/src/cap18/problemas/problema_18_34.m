function problema_18_34()
  % Problema 18.34 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): inversa de una escalera en frecuencia.
  % F(ω) en escalera: 20 para |ω| < 1, 10 para 1 < |ω| < 2 y cero fuera.
  % Planteo: F = 10·[rectángulo |ω| < 2] + 10·[rectángulo |ω| < 1]; por dualidad con el pulso, un rectángulo de
  % altura A en |ω| < W tiene inversa A sen(Wt)/(πt).
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('f(t) = %s\n', '$\dfrac{10(\operatorname{sen} 2t + \operatorname{sen} t)}{\pi t}$');
end
