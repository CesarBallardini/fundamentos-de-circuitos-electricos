function propio_14_3()
  % Ejemplo propio 14.3: un filtro de quinta armónica en lugar del banco (datos supuestos).
  % Red de tres barras del capítulo 10 con un filtro R-L-C en serie en la barra 2: Xf = 1000 Ω a 50 Hz, sintonía
  % en h = 4.7, Q = 40; XC = Xf/(1 − 1/h²), XL = XC/h², R = h·XL/Q.
  % Resultado de los apuntes: 5.5714 Ω, 150.93 mH, 3.0390 µF, 235 Hz; mínimo 5.47 Ω en h = 4.704, pico 251.22 Ω
  % en h = 4.060; 513.7 V de quinta armónica (0.48 %) y 18.25 A en el filtro.
  w = 2 * pi * 50;
  [x_c, x_l, r] = elementos(4.7);
  C = 1 / (w * x_c); L = x_l / w;
  f_t = 1 / (2 * pi * sqrt(L * C));
  zf = @(h) r + 1i * (x_l * h - x_c / h);
  media = @(h) abs(zf(h)) - sqrt(2) * r;
  con_filtro = @(h) z22(h, 0, 1, zf(h));
  opciones = optimset('TolX', 1e-10);
  [h_min, z_min] = fminbnd(@(h) abs(con_filtro(h)), 4.3, 5.2, opciones);
  [h_pico, z_pico] = fminbnd(@(h) -abs(con_filtro(h)), 2.5, 4.6, opciones);
  z_red = z22(1, 0, 0, 0);
  Y1 = ybus(1, 0, 1, zf(1));
  V = Y1 \ [112e3 * exp(6i * pi / 180) / 25i; 0; 108e3 / 8i];
  v_1 = abs(V(2));
  v_5 = 25 * con_filtro(5);
  [x_c5, x_l5, r5] = elementos(5);
  h_p5 = fminbnd(@(h) -abs(z22(h, 0, 1, r5 + 1i * (x_l5 * h - x_c5 / h))), 2.5, 4.9, opciones);
  [h_i, i_max] = fminbnd(@(h) -abs(con_filtro(h) / zf(h)), 3.5, 4.6, opciones);
  printf('XC = %.6g Ω\n', x_c);
  printf('XL = %.6g Ω\n', x_l);
  printf('R = %.6g Ω\n', r);
  printf('C = %.6g µF\n', C * 1e6);
  printf('L = %.6g mH\n', L * 1e3);
  printf('ft = %.6g Hz\n', f_t);
  printf('B = %.6g Hz\n', f_t / 40);
  printf('h de media potencia, la menor = %.6g\n', fzero(media, [4, 4.7]));
  printf('h de media potencia, la mayor = %.6g\n', fzero(media, [4.7, 5]));
  printf('tensión de los capacitores / tensión de la barra = %.6g\n', x_c / 1000);
  printf('|Zf| en h = 5 = %.6g Ω\n', abs(zf(5)));
  printf('fase de Zf en h = 5 = %.6g °\n', angle(zf(5)) * 180 / pi);
  printf('h del mínimo = %.6g\n', h_min);
  printf('|Z22| en el mínimo = %.6g Ω\n', z_min);
  printf('h del pico = %.6g\n', h_pico);
  printf('|Z22| en el pico = %.6g Ω\n', -z_pico);
  printf('h del pico estimado = %.6g\n', sqrt(x_c / (imag(z_red) + x_l)));
  printf('|Z22| en h = 5 = %.6g Ω\n', abs(con_filtro(5)));
  printf('|Z22| en h = 7 = %.6g Ω\n', abs(con_filtro(7)));
  printf('V2 de quinta armónica = %.6g V\n', abs(v_5));
  printf('V2 de quinta armónica = %.6g %%\n', 100 * abs(v_5) / v_1);
  printf('V2 de quinta con el banco = %.6g %%\n', 100 * 25 * abs(z22(5, 1, 1, 0)) / v_1);
  printf('V2 de quinta sin compensación = %.6g %%\n', 100 * 25 * abs(z22(5, 0, 1, 0)) / v_1);
  printf('corriente del filtro en la quinta = %.6g A\n', abs(v_5 / zf(5)));
  printf('h de sintonía con C un 5 %% menor = %.6g\n', 1 / (w * sqrt(L * 0.95 * C)));
  printf('h del pico con la sintonía en 5 = %.6g\n', h_p5);
  printf('corriente máxima del filtro por ampere = %.6g A\n', -i_max);
  printf('f de la corriente máxima = %.6g Hz\n', 50 * h_i);
end

function [x_c, x_l, r] = elementos(h_t)
  % XC, XL (a 50 Hz) y R del filtro con Xf = 1000 Ω y Q = 40, sintonizado en h_t.
  x_c = 1000 / (1 - 1 / h_t^2);
  x_l = x_c / h_t^2;
  r = h_t * x_l / 40;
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
