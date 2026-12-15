function problema_18_45()
  % Problema 18.45 (Alexander y Sadiku, 3.ª ed., sección 18.4): RL con Thévenin y entrada exponencial.
  % Fuente vs = 10e^(−2t)u(t) V; 2 Ω en serie hacia 2 Ω en paralelo con 1 H; i es la corriente del inductor.
  % Planteo: Thévenin de la fuente con los dos resistores: Vth = Vs/2, Rth = 1 Ω; I = 5/((2 + jω)(1 + jω)).
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('i(t) = %s A\n', '$5(e^{-t} - e^{-2t})u(t)$');
end
