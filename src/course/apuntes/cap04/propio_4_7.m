function propio_4_7()
  % Ejemplo propio 4.7 (apuntes del capítulo 4, sección 4.10): sensibilidad de un puente casi equilibrado.
  % Thevenin desde el galvanómetro: VTh = v1 − v2, RTh = R1 ∥ R2 + R3 ∥ Rx, I = VTh/(RTh + Rm).
  % Resultado de los apuntes: con Rx = 2.1 kΩ, VTh = −0.1075 V, RTh = 1344.1 Ω, I = −77.13 µA.
  [v_th, r_th, i] = thevenin(2100);
  printf('VTh = %.6g V\n', v_th);
  printf('RTh = %.6g Ω\n', r_th);
  printf('I = %.6g µA\n', i * 1e6);
  for rx = [2002 2020 2200]
    [~, ~, i] = thevenin(rx);
    printf('I con %d Ω = %.6g µA\n', rx, i * 1e6);
  end
end

function [v_th, r_th, i] = thevenin(r_x)
  % VTh [V], RTh [Ω] e I [A] del puente con la resistencia medida r_x [Ω].
  v = 10; r1 = 1e3; r2 = 2e3; r3 = 1e3; r_m = 50;
  v_th = v * r2 / (r1 + r2) - v * r_x / (r3 + r_x);
  r_th = r1 * r2 / (r1 + r2) + r3 * r_x / (r3 + r_x);
  i = v_th / (r_th + r_m);
end
