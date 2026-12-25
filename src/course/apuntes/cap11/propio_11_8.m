function propio_11_8()
  % Ejemplo propio 11.8 (sección 11.9.2): una factura con cargo por demanda y recargo por fp (datos supuestos).
  % fp = WP/√(WP² + WQ²); recargo 1 % por centésima completa bajo 0.90; banco para fp medio 0.96 en 600 h.
  % Resultado de los apuntes: fp = 0.742, factura USD 44 111.00; banco USD 11 250; después USD 38 390.00.
  D = 1200; WP = 420e3; WQ = 380e3;    % kW, kWh, kvarh
  [total, fp, cent, recargo] = factura(D, WP, WQ);
  WQ2 = WP * tan(acos(0.96));
  Qc = (WQ - WQ2) / 600;
  banco = 450;
  [despues, fp2] = factura(D, WP, WQ2);
  printf('fp medio = %.6g\n', fp);
  printf('centésimas por debajo de 0.90 = %.6g\n', cent);
  printf('recargo = %.8g USD\n', recargo);
  printf('factura = %.8g USD\n', total);
  printf('WQ con fp 0.96 = %.6g Mvarh\n', WQ2 / 1e3);
  printf('Qc = %.6g Mvar\n', Qc / 1e3);
  printf('costo del banco = %.6g USD\n', 25 * banco);
  printf('factura después = %.8g USD\n', despues);
  printf('fp medio después = %.6g\n', fp2);
  printf('meses para pagar el banco = %.6g\n', 25 * banco / recargo);
  printf('demanda en kVA con fp 0.742 = %.6g kVA\n', D / fp);
  printf('demanda en kVA con fp 0.96 = %.6g kVA\n', D / 0.96);
end

function [total, fp, cent, recargo] = factura(D, WP, WQ)
  % La factura del mes en USD: demanda en kW, energías en kWh y kvarh.
  fp = WP / hypot(WP, WQ);
  cent = max(0, floor(round((0.90 - fp) * 100 * 1e9) / 1e9));
  demanda = 9.00 * D;
  energia = 0.075 * min(WP, 100000) + 0.062 * max(WP - 100000, 0);
  recargo = cent / 100 * (demanda + energia);
  total = 250 + demanda + energia + recargo;
end
