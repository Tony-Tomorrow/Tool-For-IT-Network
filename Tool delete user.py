from telethon.sync import TelegramClient
from telethon.tl.functions.channels import GetParticipantsRequest
from telethon.tl.types import ChannelParticipantsSearch
import time


# 🔐 Thông tin tài khoản Telegram của bạn
api_id = 27118653
api_hash = 'df18dd067e03aedaa42296c0a9ec24d3'
phone_number = '+84902392631'


# 🆔 ID nhóm từ link bạn cung cấp
GROUP_ID = -1002821382928


# ✅ Danh sách user cần giữ lại (user ID số)
WHITELIST_USER_IDS = {


    1767769751,
    1526085488,  
    6568702056,  
    6942646485,  
    6987986680,  
    6260129182,  
    1050392356,  
    6021845216,  
    1814362667,  
    5503182808,  
    1813967931,  
    6368181645,  
    6902420689,  
    1309496871,  
    6010809218,  
    7258006703,  
    8171363847,  
    6872089243,  
    6415919574,  
    1375840188,  
    2056720382,  
    5156485404,  
    925208357,  
    1617116137,  
    5033891166,  
    1631952361,  
    2105566174,  
    2041284163,  
    1715832451,  
    5403649199,  
    914036954,  
    5611573144,  
    5372036374,  
    5492616528,  
    1897047527,  
    5692194455,  
    5758765292,  
    5697515660,  
    5590767079,  
    5994430910,  
    6267713170,  
    5800147902,  
    1996085234,  
    5231399203,  
    5571252129,  
    6226119960,  
    1139626394,  
    1700205406,  
    834808860,  
    5400324122,  
    1848804666,  
    5355694081,  
    813744018,  
    6461594040,  
    5562151034,  
    1823784732,  
    5728287425,  
    6584548505,  
    6320767537,  
    1677505889,  
    1483177052,  
    5357767260,  
    5700322088,  
    6678084820,  
    1751894961,  
    1680490233,  
    5277265253,  
    6411515773,  
    6397751189,  
    6612856300,  
    6493288657,  
    6776702003,  
    6927749884,  
    5052823265,  
    6569268498,  
    6608438983,  
    5405367250,  
    1802968822,  
    5692286522,  
    5873025933,  
    5812307157,  
    6172009906,  
    5533768719,  
    5309127212,  
    4622734869,  
    5871622435,  
    1586081332,  
    7108923890,  
    2092107026,  
    1036956847,  
    5057320807,  
    919990778,  
    1919440686,  
    5994430910,  
    7153891218,  
    5724645769,  
    5647890091,  
    1886342481,  
    1674652037,  
    5759942451,  
    5615028708,  
    7197013950,  
    6045451653,  
    5665282734,  
    5699162325,  
    6698814252,  
    5857020861,  
    6550055501,  
    7095017410,  
    5358825425,  
    6510077367,  
    7390278244,  
    7359430356,  
    7296851740,  
    7448767323,  
    6602877466,  
    5210104160,  
    1476776721,  
    7349305763,  
    723534092,  
    843310853,  
    7456114274,  
    7182686029,  
    6056092254,  
    6676888474,  
    1354920449,  
    2059757938,  
    5075940251,  
    7377232712,  
    7261259479,  
    7190306097,  
    737591393,  
    5403649199,  
    6404872869,  
    5882844605,  
    1654028519,  
    7705493477,  
    7797375138,  
    6021382479,  
    5894013129,  
    5034908349,  
    6225744314,  
    7825105169,  
    7133823918,  
    1922869887,  
    1928518270,  
    5104312949,  
    7562890120,  
    2130919487,  
    6530359363,  
    8067916693,  
    5673901888,  
    6453420367,  
    6673837792,  
    7761061776,  
    7660242125,  
    6483107208,  
    2099664543,  
    5199592659,  
    1620322372,  
    1261349608,  
    6365544582,  
    7544637776,  
    5416476766,  
    6266412692,  
    6482312748,  
    6370715028,  
    2005541565,  
    5869705699,  
    6564322911,  
    956607803,  
    5988327003,  
    2073461505,  
    5019478976,  
    6296670306,  
    1420324274,  
    5935344383,  
    1188692739,  
    1093494576,  
    6421833885,  
    6262033438,  
    1227710752,  
    5008881744,  
    7400659207,  
    6449829254,
    7182018173,
    8101868089,
    7910154081,
    1409522212,
    5644146133
}


# ⚙️ Tạo session Telethon
client = TelegramClient('session_cleaner', api_id, api_hash)


def main():
    client.start(phone_number)
    print("✅ Đăng nhập Telegram thành công")


    print("🔍 Đang tìm nhóm qua danh sách hội thoại...")
    dialogs = client.get_dialogs()
    entity = None
    for dialog in dialogs:
        if dialog.is_group and dialog.entity.id == abs(GROUP_ID):
            entity = dialog.entity
            break


    entity = client.get_entity(GROUP_ID)
    offset = 0
    limit = 500
    all_participants = []


    print(f"Tên nhóm: {entity.title} | Loại: {type(entity)}")
    print("📥 Đang lấy danh sách thành viên nhóm...")
    while True:
        participants = client(GetParticipantsRequest(
            channel=entity,
            filter=ChannelParticipantsSearch(''),
            offset=offset,
            limit=limit,
            hash=0
        ))
        if not participants.users:
            break
        all_participants.extend(participants.users)
        offset += len(participants.users)


    print(f"🔍 Tổng số thành viên nhóm: {len(all_participants)}")


    count_kicked = 0
    count_deleted_accounts = 0
    count_bots = 0
    
    for user in all_participants:
        # Kiểm tra bot
        if user.bot:
            print(f"🤖 Bỏ qua bot: {user.first_name} (@{user.username}) - {user.id}")
            count_bots += 1
            continue
            
        # Kiểm tra whitelist trước
        if user.id in WHITELIST_USER_IDS:
            print(f"✅ Giữ lại: {user.first_name} (@{user.username}) - {user.id}")
            continue

        # Kick tài khoản đã bị xóa
        if user.deleted:
            try:
                client.kick_participant(entity, user.id)
                print(f"🗑️ Đã kick tài khoản đã bị xóa: {user.first_name} (@{user.username}) - {user.id}")
                count_deleted_accounts += 1
                time.sleep(1)
            except Exception as e:
                print(f"⚠️ Không thể kick tài khoản đã bị xóa {user.id}: {e}")
            continue
            
        # Kick tài khoản không có tên (có thể là tài khoản đã bị xóa)
        if not user.first_name and not user.last_name:
            try:
                client.kick_participant(entity, user.id)
                print(f"❓ Đã kick tài khoản không có tên (có thể đã bị xóa): {user.id}")
                count_deleted_accounts += 1
                time.sleep(1)
            except Exception as e:
                print(f"⚠️ Không thể kick tài khoản không có tên {user.id}: {e}")
            continue

        # Kick user không trong whitelist
        try:
            client.kick_participant(entity, user.id)
            print(f"❌ Đã kick: {user.first_name} (@{user.username}) - {user.id}")
            count_kicked += 1
            time.sleep(1)
        except Exception as e:
            print(f"⚠️ Không thể kick {user.id}: {e}")

    print(f"\n🏁 Hoàn tất!")
    print(f"📊 Thống kê:")
    print(f"   - Đã kick: {count_kicked} user không có trong danh sách giữ lại")
    print(f"   - Đã kick tài khoản đã bị xóa: {count_deleted_accounts}")
    print(f"   - Bot: {count_bots}")
    print(f"   - Tổng thành viên: {len(all_participants)}")


if __name__ == '__main__':
    with client:
        main()



