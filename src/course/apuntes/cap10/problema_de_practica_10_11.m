function problema_de_practica_10_11()
  % Problema de práctica 10.11 (Alexander y Sadiku, 3.ª ed., sección 10.7, p. 432): un seguidor con dos capacitores.
  % Figura 10.32, ω = 5000 rad/s: 10 nF → −j20 kΩ, 20 nF → −j10 kΩ; Vo = VY; io por el capacitor de 10 nF.
  % Respuesta del libro: vo = 0.667 sen 5000t V, io = 66.67 sen 5000t µA.
  w = 5000;
  Z1 = 1 / (1i * w * 10e-9) / 1e3;
  Z2 = 1 / (1i * w * 20e-9) / 1e3;
  A = [1/10 + 1/Z1 + 1/20,  -1/Z1 - 1/20;
       -1/20,               1/20 + 1/Z2];
  x = A \ [2/10; 0];
  io = (x(2) - x(1)) / Z1 * 1e3;
  printf('Vo = %.6g%+.6gj V\n', partes(x(2)));
  printf('io = %.6g%+.6gj µA\n', partes(io));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
