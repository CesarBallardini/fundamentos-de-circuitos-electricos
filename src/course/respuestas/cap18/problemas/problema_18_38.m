function problema_18_38()
  % Problema 18.38 (Alexander y Sadiku, 3.ª ed., sección 18.4): RL serie con un escalón.
  % RL serie de 1 Ω y 1 H alimentado por un escalón unitario de tensión; i es la corriente de la malla.
  % Planteo: Vs = πδ(ω) + 1/jω; I = Vs/(1 + jω) = πδ(ω) + 1/jω − 1/(1 + jω).
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('i(t) = %s A\n', '$(1 - e^{-t})u(t)$');
end
