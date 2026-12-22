function propio_4_5()
  % Ejemplo propio 4.5 (apuntes del capítulo 4, sección 4.6): equivalente de una red vista desde una barra.
  % Dos fuentes reales en paralelo desde la barra 3: 250 V con 1 Ω y 240 V con 2 Ω; carga de 10 Ω.
  % Resultado de los apuntes: IN = 370 A, RTh = 0.6667 Ω, VTh = 246.67 V, V3 = 231.25 V; sin 1-3, V3 = 200 V.
  i_n = 250 / (0.5 + 0.5) + 240 / (1 + 1);
  r_th = 1 / (1/1 + 1/2);
  v_th = i_n * r_th;
  v3 = v_th * 10 / (r_th + 10);
  G = [1/0.5 + 1/0.5, 0,         -1/0.5;
       0,             1/1 + 1/1, -1/1;
       -1/0.5,       -1/1,        1/0.5 + 1/1 + 1/10];
  v = G \ [250/0.5; 240/1; 0];
  printf('IN = %.6g A\n', i_n);
  printf('RTh = %.6g Ω\n', r_th);
  printf('VTh = %.6g V\n', v_th);
  printf('Scc = %.6g kW\n', v_th * i_n / 1e3);
  printf('V3 = %.6g V\n', v3);
  printf('IL = %.6g A\n', v3 / 10);
  printf('PL = %.6g kW\n', v3^2 / 10 / 1e3);
  printf('v1 = %.6g V\n', v(1));
  printf('v2 = %.6g V\n', v(2));
  printf('V3 nodal = %.6g V\n', v(3));
  printf('RTh sin 1-3 = %.6g Ω\n', 1 + 1);
  printf('VTh sin 1-3 = %.6g V\n', 240);
  printf('IN sin 1-3 = %.6g A\n', 240 / (1 + 1));
  printf('V3 sin 1-3 = %.6g V\n', 240 * 10 / (2 + 10));
end
