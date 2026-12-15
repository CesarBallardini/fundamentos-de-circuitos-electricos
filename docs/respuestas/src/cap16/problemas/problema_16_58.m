function problema_16_58()
  % Problema 16.58 (Alexander y Sadiku, 3.ª ed., sección 16.6): síntesis de un pasaaltos inversor.
  R1 = 1e3;
  C1 = 0.1 / R1;           % R1 C1 = 0.1 s
  C2 = C1;                 % C2/C1 = 1
  printf('C1 = %.6g µF\n', C1 * 1e6);
  printf('C2 = %.6g µF\n', C2 * 1e6);
end
