function problema_2_37()
  % Problema 2.37 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): el resistor que toma 10 V.
  % LTK da la corriente; R = 10 V / i (figura 2.101).
  i = (20 - 10 + 30) / 10;   % LTK: 20 - 10 - 10 i + 30 = 0
  printf('R = %.6g Ω\n', 10 / i);
end
