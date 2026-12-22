function problema_de_practica_7_19()
  % Problema de práctica 7.19 (Alexander y Sadiku, 3.ª ed., sección 7.9, p. 295): el retraso de una alarma.
  % Figura 7.74: 9 V, 10 kΩ y S cargan 80 µF; en paralelo, R (0 a 6 kΩ) y la alarma de 4 kΩ, que actúa con 120 µA.
  % Respuesta del libro: entre 47.23 ms y 124 ms.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  C = 80e-6; umbral = 120e-6;
  nombres = {'R nulo', 'R de 6 kΩ'};
  valores = [0 6e3];
  for k = 1:2
    R = valores(k);
    tau = par([10e3, R + 4e3]) * C;
    i_final = 9 / (10e3 + R + 4e3);
    printf('τ con %s = %.6g ms\n', nombres{k}, tau * 1e3);
    printf('i final con %s = %.6g µA\n', nombres{k}, i_final * 1e6);
    printf('t con %s = %.6g ms\n', nombres{k}, -tau * log(1 - umbral / i_final) * 1e3);
  end
end
