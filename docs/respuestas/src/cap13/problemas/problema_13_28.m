function problema_13_28()
  % Problema 13.28 (Alexander y Sadiku, 3.ª ed., sección 13.3): reactancia que maximiza la potencia de la carga.
  % Se anula la reactancia de Zent = 8 + j12 - jX + 100/(20 + j15).
  reflejada = 10^2 / (20 + 15j);   % w^2 M^2/Z22
  printf('X = %.6g Ω\n', 12 + imag(reflejada));
end
