function ejemplo_10_10()
  % Ejemplo 10.10 (Alexander y Sadiku, 3.ª ed., sección 10.6, pp. 429–430): Norton con una fuente en el medio.
  % Equivalente de Norton y división de corriente.
  % Respuesta del libro: ZN = 5 Ω, IN = 3 + j8 A, Io = 1.465∠38.48° A.
  ZN = 5;                                     % las ramas 8 - j2 y 10 + j4 no tocan al terminal a
  IN = 40i/5 + 3;                             % el corto: los 5 Ω y la fuente de 3 A
  Io = IN * ZN / (ZN + 20 + 15i);
  printf('ZN = %.6g%+.6gi Ω\n', partes(ZN));
  printf('IN = %.6g%+.6gi A\n', partes(IN));
  printf('Io = %.6g%+.6gi A\n', partes(Io));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
