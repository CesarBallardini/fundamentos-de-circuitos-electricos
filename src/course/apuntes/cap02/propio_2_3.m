function propio_2_3()
  % Ejemplo propio 2.3 (apuntes del capítulo 2, sección 2.4): lazo con una fuente dependiente.
  % LTK en sentido horario: -18 + 2i + 4i + 3i = 0.
  % Resultado de los apuntes: i = 2 A; 4 V, 8 V y 6 V; 36 W entregados y 36 W absorbidos.
  i = 18 / (2 + 4 + 3);   % A
  v_r1 = 2 * i; v_dep = 4 * i; v_r2 = 3 * i;
  printf('i = %.6g A\n', i);
  printf('vR1 = %.6g V\n', v_r1);
  printf('vdep = %.6g V\n', v_dep);
  printf('vR2 = %.6g V\n', v_r2);
  printf('p entregada = %.6g W\n', 18 * i);
  printf('p absorbida = %.6g W\n', (v_r1 + v_dep + v_r2) * i);
end
