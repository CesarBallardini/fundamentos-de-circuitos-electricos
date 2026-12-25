function propio_14_2()
  % Ejemplo propio 14.2: la resonancia del banco de capacitores con la red (datos supuestos).
  % Red de tres barras del capítulo 10; reactancias inductivas por h, la del banco por 1/h, fuentes apagadas.
  % Estimación h = √(Scc/QC); barrido de |Z22(h)| sin la carga y con ella; amplificación |V2|/(XC/h) en el pico.
  % Resultado de los apuntes: h estimado 7.320; pico sin la carga 4988 Ω en h = 7.321; con la carga 1166.08 Ω en
  % h = 8.2815, fase nula en h = 8.240; amplificación 9.66.
  z_red = z22(1, 0, 0, 0);
  scc = 132^2 / imag(z_red);
  qc = 132^2 * 1e-3;
  opciones = optimset('TolX', 1e-10);
  [h_vacia, z_vacia] = fminbnd(@(h) -abs(z22(h, 1, 0, 0)), 6, 9, opciones);
  [h_carga, z_carga] = fminbnd(@(h) -abs(z22(h, 1, 1, 0)), 6, 11, opciones);
  h_fase = fzero(@(h) imag(z22(h, 1, 1, 0)), [7.5, 9]);
  printf('Zred en 50 Hz = %.6g%+.6gj Ω\n', real(z_red), imag(z_red));
  printf('Scc = %.6g MVA\n', scc);
  printf('QC = %.6g Mvar\n', qc);
  printf('h estimado = %.6g\n', sqrt(scc / qc));
  printf('h del pico sin la carga = %.6g\n', h_vacia);
  printf('|Z22| en el pico sin la carga = %.6g Ω\n', -z_vacia);
  printf('h del pico con la carga = %.6g\n', h_carga);
  printf('|Z22| en el pico con la carga = %.6g Ω\n', -z_carga);
  printf('h de la fase nula con la carga = %.6g\n', h_fase);
  printf('Ibanco/Iinyectada = %.6g\n', -z_carga / (1e3 / h_carga));
  printf('|Z22| en h = 5 con el banco = %.6g Ω\n', abs(z22(5, 1, 1, 0)));
  printf('|Z22| en h = 5 sin el banco = %.6g Ω\n', abs(z22(5, 0, 1, 0)));
end

function z = z22(h, banco, carga, zf)
  % Impedancia vista desde la barra 2 en el orden armónico h, con o sin el banco y la carga; zf (0 si no hay) es
  % una rama más entre la barra 2 y tierra.
  Y = ybus(h, banco, carga, zf);
  Z = inv(Y);
  z = Z(2, 2);
end

function Y = ybus(h, banco, carga, zf)
  % Ybus de la red de tres barras en el orden armónico h, con las fuentes apagadas (datos supuestos del
  % capítulo 10): líneas 9.6 + j32, 14.4 + j48 y 6 + j20 Ω; generador detrás de j25 Ω (barra 1); red externa
  % detrás de j8 Ω (barra 3); carga 200 + j60 Ω y banco de j1 mS en la barra 2.
  z = @(zz) real(zz) + 1i * imag(zz) * h;
  y12 = 1 / z(9.6 + 32i); y13 = 1 / z(14.4 + 48i); y23 = 1 / z(6 + 20i);
  Y = [y12 + y13 + 1 / (25i * h),  -y12,       -y13;
       -y12,                       y12 + y23,  -y23;
       -y13,                       -y23,       y13 + y23 + 1 / (8i * h)];
  if carga, Y(2, 2) = Y(2, 2) + 1 / z(200 + 60i); end
  if banco, Y(2, 2) = Y(2, 2) + 1e-3i * h; end
  if zf ~= 0, Y(2, 2) = Y(2, 2) + 1 / zf; end
end
