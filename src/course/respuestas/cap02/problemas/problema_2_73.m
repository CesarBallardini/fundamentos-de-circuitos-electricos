function problema_2_73()
  % Problema 2.73 (Alexander y Sadiku, 3.ª ed., sección 2.8): la resistencia desconocida de un medidor.
  % Divisor de corriente: I/2 en cada rama si R = 20 + Rx (figura 2.133).
  Rx = 65 - 20;   % R = 20 + Rx
  printf('Rx = %.6g Ω\n', Rx);
end
