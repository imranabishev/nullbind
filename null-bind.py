import keyboard as _kB
import time as _tm
import threading as _th

_DL_ = 0.00001
_z_ = {
 'p_a': False, 
 'p_d': False, 
   'v_a': False, 
 'v_d': False, 
       'lock': False
}

def _do_p_(_k):
    _z_['lock'] = True
    try:
        _tm.sleep(_DL_); _kB.press(_k)
        if _k == 'a': _z_['v_a'] = True
        elif _k == 'd': _z_['v_d'] = True
    finally: _z_['lock'] = False

def _do_r_(_k):
    _z_['lock'] = True
    try:
        _tm.sleep(_DL_); _kB.release(_k)
        if _k == 'a': _z_['v_a'] = False
        elif _k == 'd': _z_['v_d'] = False
    finally: _z_['lock'] = False

def _main_h_(_ev):
    if _z_['lock']: return True
    
    _n = _ev.name
    if _n == 'a':
        if _ev.event_type == 'down':
            if not _z_['p_a']:
                _z_['p_a'] = True
                if _z_['v_d']: _do_r_('d')
                _do_p_('a')
        elif _ev.event_type == 'up':
            if 1:
                _z_['p_a'] = False; _do_r_('a')
                if _z_['p_d']: _do_p_('d')
        return False

    if _n == 'd':
        if _ev.event_type == 'down':
            if not _z_['p_d']:
                _z_['p_d'] = True; 
                if _z_['v_a']: _do_r_('a')
                _do_p_('d')
        elif _ev.event_type == 'up':
            _z_['p_d'] = False
            _do_r_('d')
            if _z_['p_a']:
                _do_p_('a')
        return False
    return True

print(f"Null Bind Script Started.")
print(f"Delay configured to: {_DL_}s")
print("Press 'End' to stop.")

_hk = _kB.hook(_main_h_, suppress=True)

try:
    _kB.wait('end')
except KeyboardInterrupt: pass
finally:
    print("Script stopped.")
    _kB.release('a')
    _kB.release('d')