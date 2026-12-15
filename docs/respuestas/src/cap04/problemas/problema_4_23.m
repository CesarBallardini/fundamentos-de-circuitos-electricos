function problema_4_23()
  % Problema 4.23 (Alexander y Sadiku, 3.ª ed., sección 4.4): corriente y potencia del resistor de 8 Ω.
  % 3 A con 10 ohm -> 30 V con 10 ohm (18 ohm con el 8); 15 V con 3 ohm -> 5 A; LCK en m.
  vm = (30 / 18 + 5) / (1 / 18 + 1 / 6 + 1 / 3);   % LCK en m
  i8 = (30 - vm) / 18;
  printf('i 8 Ω = %.6g A\n', i8);
  printf('p 8 Ω = %.6g W\n', 8 * i8^2);
end
