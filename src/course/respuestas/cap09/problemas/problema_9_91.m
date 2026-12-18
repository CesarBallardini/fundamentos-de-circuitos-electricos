function problema_9_91()
  % Problema 9.91 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): un capacitor que anula la reactancia.
  % La reactancia -1/(omega C) cancela la parte imaginaria del paralelo.
  omega = 2 * pi * 10e6;
  X = imag(1 / (1 / 300 + 1 / (1j * omega * 20e-6)));   % parte imaginaria de 300 Ω || 20 µH
  printf('C = %.6g pF\n', 1 / (omega * X) * 1e12);
end
