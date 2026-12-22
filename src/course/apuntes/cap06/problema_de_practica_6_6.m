function problema_de_practica_6_6()
  % Problema de práctica 6.6 (Alexander y Sadiku, 3.ª ed., sección 6.3, p. 225): capacitancia equivalente.
  % Figura 6.17: (50 || 70) en serie con [20 || (60 serie 120)].
  % Respuesta del libro: 40 µF.
  serie = @(a, b) a * b / (a + b);
  Cp1 = 50 + 70;            % µF, paralelo de la entrada
  Cs = serie(60, 120);      % µF, rama lateral
  Cp2 = 20 + Cs;            % µF
  printf('Cp1 = %.6g µF\n', Cp1);
  printf('Cs = %.6g µF\n', Cs);
  printf('Cp2 = %.6g µF\n', Cp2);
  printf('Ceq = %.6g µF\n', serie(Cp1, Cp2));
end
