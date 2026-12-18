function ejemplo_13_12()
  % Ejemplo 13.12 (Alexander y Sadiku, 3.ª ed., sección 13.7, p. 585): un banco trifásico Y-Δ para una carga de 42 kVA.
  % Y-Delta: ILs = S/(sqrt(3) VLs), ILp = n ILs/sqrt(3), VLp = sqrt(3) VLs/n; S/3 por unidad.
  % Respuesta del libro: ILs = 101 A, ILp = 292 A, VLp = 83.14 V, 14 kVA por transformador.
  n = 5; S = 42e3; VLs = 240;
  ILs = S / (sqrt(3) * VLs);
  printf('conexión = %s\n', 'Y-Δ');
  printf('ILs = %.6g A\n', ILs);
  printf('ILp = %.6g A\n', n * ILs / sqrt(3));
  printf('VLp = %.6g V\n', sqrt(3) * VLs / n);
  printf('S por transformador = %.6g kVA\n', S / 3 / 1e3);
end
